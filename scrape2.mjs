// Full Bollywood scraper: Wikipedia film lists + JioSaavn tracks
// Run: ego-browser nodejs -e "await import('file:///C:/Users/azad/pandora/rstudio/cool/songs/scrape2.mjs')"

const fs = await import('node:fs/promises');
const OUTPUT   = 'C:/Users/azad/pandora/rstudio/cool/songs/scraped2.json';
const YEARS    = [2000,2001,2002,2003,2004,2005,2006,2007,2008,2009,2010];
const DELAY_MS = 400; // be polite to JioSaavn

// Films already in the app — skip them
const ALREADY_HAVE = new Set([
  'Kaho Naa... Pyaar Hai','Mohabbatein','Mission Kashmir',
  'Dil Chahta Hai','Lagaan','Kabhi Khushi Kabhie Gham',
  'Devdas','Saathiya','Kal Ho Naa Ho','Chalte Chalte',
  'Koi... Mil Gaya','Musafir',
]);

const sleep = ms => new Promise(r => setTimeout(r, ms));

async function jioSearch(query, year) {
  const url = `https://www.jiosaavn.com/api.php?__call=search.getAlbumResults&q=${encodeURIComponent(query)}&_format=json&_marker=0&ctx=web6dot0`;
  const r = await fetch(url, { headers: { 'User-Agent': 'Mozilla/5.0' } });
  const data = await r.json();
  if (!data?.results?.length) return null;
  // Pick best match: same year preferred, then first result
  const yearMatch = data.results.find(a => a.year == year && a.language === 'hindi');
  const hindiMatch = data.results.find(a => a.language === 'hindi');
  return yearMatch || hindiMatch || data.results[0];
}

async function jioAlbumSongs(albumId) {
  const url = `https://www.jiosaavn.com/api.php?__call=content.getAlbumDetails&albumid=${albumId}&_format=json&_marker=0&ctx=web6dot0`;
  const r = await fetch(url, { headers: { 'User-Agent': 'Mozilla/5.0' } });
  const data = await r.json();
  if (!data?.songs) return { composer: '', songs: [] };
  const composer = data.songs[0]?.music || '';
  const seen = new Set();
  const songs = data.songs
    .map(s => ({ title: s.song?.replace(/&amp;/g,'&').trim(), singers: s.singers?.trim() || '' }))
    .filter(s => { if (!s.title || seen.has(s.title)) return false; seen.add(s.title); return true; });
  return { composer, songs };
}

// Load existing progress
let results = [];
try {
  results = JSON.parse(await fs.readFile(OUTPUT, 'utf8'));
  console.log(`Resuming — ${results.length} albums already scraped\n`);
} catch { console.log('Starting fresh\n'); }

const doneMovies = new Set(results.map(r => r.movie));

const task = await createTaskSpace('bollywood-scrape-full');
const page = task.page('p1');

for (const year of YEARS) {
  console.log(`\n${'─'.repeat(40)}`);
  console.log(`📅 ${year}`);
  console.log('─'.repeat(40));

  // Step 1: Get film list from Wikipedia
  await page.goto(`https://en.wikipedia.org/wiki/List_of_Hindi_films_of_${year}`);
  await page.waitForSelector('table.wikitable');

  const films = await page.evaluate(() => {
    const films = [];
    document.querySelectorAll('table.wikitable').forEach(table => {
      table.querySelectorAll('tr').forEach(row => {
        // Skip header rows
        if (row.querySelector('th') && !row.querySelector('td')) return;
        // First td with a link that isn't a redlink
        const link = [...row.querySelectorAll('td a')]
          .find(a => !a.href.includes('redlink') && !a.href.includes('action=edit'));
        if (link) {
          const title = link.textContent.trim();
          if (title && title.length > 1) films.push(title);
        }
      });
    });
    // Deduplicate
    return [...new Set(films)];
  });

  console.log(`  Wikipedia: ${films.length} films found`);

  // Step 2: For each film, search JioSaavn
  for (const film of films) {
    if (ALREADY_HAVE.has(film) || doneMovies.has(film)) {
      process.stdout.write('.');
      continue;
    }

    await sleep(DELAY_MS);

    try {
      const album = await jioSearch(film, year);
      if (!album) {
        process.stdout.write('✗');
        continue;
      }

      // Sanity check: album name should roughly match film name
      const normalize = s => s.toLowerCase().replace(/[^a-z0-9]/g,'');
      const filmNorm  = normalize(film);
      const albumNorm = normalize(album.title);
      const overlap = filmNorm.length > 3 && (albumNorm.includes(filmNorm.slice(0,6)) || filmNorm.includes(albumNorm.slice(0,6)));
      if (!overlap) {
        process.stdout.write('?');
        continue;
      }

      const { composer, songs } = await jioAlbumSongs(album.albumid);
      if (!songs.length) {
        process.stdout.write('∅');
        continue;
      }

      results.push({ year, movie: film, composer, songs });
      doneMovies.add(film);
      await fs.writeFile(OUTPUT, JSON.stringify(results, null, 2));
      process.stdout.write(`\n  ✓ ${film} (${songs.length} songs, ${composer})`);

    } catch(e) {
      process.stdout.write('E');
    }
  }
  console.log('');
}

await task.finish({ keep: [] });
console.log(`\n\nDone! ${results.length} albums saved to ${OUTPUT}`);
