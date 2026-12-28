import json, os

with open('C:/Users/azad/pandora/rstudio/cool/songs/scraped2.json', encoding='utf-8') as f:
    scraped = json.load(f)

already_have = {
    'Kaho Naa... Pyaar Hai','Mohabbatein','Mission Kashmir',
    'Dil Chahta Hai','Lagaan','Kabhi Khushi Kabhie Gham',
    'Devdas','Saathiya','Kal Ho Naa Ho','Chalte Chalte',
    'Koi... Mil Gaya','Musafir',
}

hardcoded = [
  {'year':2000,'movie':'Kaho Naa... Pyaar Hai','composer':'Rajesh Roshan','songs':[
    {'title':'Kaho Naa Pyaar Hai','singers':'Udit Narayan'},
    {'title':'Ek Pal Ka Jeena','singers':'Lucky Ali'},
    {'title':'Na Tum Jaano Na Hum','singers':'Lucky Ali'},
    {'title':'Dil Ne Dil Ko Pukara','singers':'Kumar Sanu, Alka Yagnik'},
    {'title':'Pyaar Ki Kashti Mein','singers':'Kumar Sanu, Alka Yagnik'},
    {'title':'Chand Sitare','singers':'Kavita Krishnamurthy'},
  ]},
  {'year':2000,'movie':'Mohabbatein','composer':'Jatin-Lalit','songs':[
    {'title':'Mohabbatein Lutaaunga','singers':'Udit Narayan'},
    {'title':'Aankhein Khuli Ho Ya Bandh','singers':'Udit Narayan, Kavita Krishnamurthy'},
    {'title':'Pairon Mein Bandhan Hai','singers':'Kavita Krishnamurthy, Udit Narayan'},
    {'title':'Humko Humise Chura Lo','singers':'Lata Mangeshkar'},
    {'title':'Jab Main Kehta Hoon','singers':'Udit Narayan'},
    {'title':'Chalte Chalte','singers':'Kavita Krishnamurthy'},
  ]},
  {'year':2000,'movie':'Mission Kashmir','composer':'Shankar-Ehsaan-Loy','songs':[
    {'title':'Bumbro Bumbro','singers':'Kavita Krishnamurthy, Udit Narayan'},
    {'title':'Rind Posh Maal','singers':'Kavita Krishnamurthy'},
    {'title':'Kehta Hai Dil Baar Baar','singers':'Udit Narayan'},
    {'title':'Ae Maa Kasam','singers':'Kumar Sanu'},
  ]},
  {'year':2001,'movie':'Dil Chahta Hai','composer':'Shankar-Ehsaan-Loy','songs':[
    {'title':'Dil Chahta Hai','singers':'Udit Narayan, Sadhana Sargam, Kavita Krishnamurthy'},
    {'title':'Jaane Kyun','singers':'Shankar Mahadevan'},
    {'title':'Koi Kahe Kehta Rahe','singers':'KK, Shankar Mahadevan'},
    {'title':'Woh Ladki Hai Kahaan','singers':'Shankar Mahadevan, Kavita Krishnamurthy'},
    {'title':'Tanhayee','singers':'KK, Mahalakshmi Iyer'},
    {'title':'Kaisi Hai Yeh Rut','singers':'KK, Alisha Chinai'},
  ]},
  {'year':2001,'movie':'Lagaan','composer':'A.R. Rahman','songs':[
    {'title':'Ghanan Ghanan','singers':'Udit Narayan, Alka Yagnik'},
    {'title':'Radha Kaise Na Jale','singers':'Asha Bhosle, Udit Narayan'},
    {'title':'Mitwa','singers':'Udit Narayan, Shankar Mahadevan'},
    {'title':'O Palanhare','singers':'Lata Mangeshkar, Udit Narayan'},
    {'title':'Chale Chalo','singers':'A.R. Rahman (chorus)'},
    {'title':'O Rey Chhori','singers':'Udit Narayan, Alka Yagnik'},
  ]},
  {'year':2001,'movie':'Kabhi Khushi Kabhie Gham','composer':'Jatin-Lalit / Sandesh Shandilya','songs':[
    {'title':'Kabhi Khushi Kabhie Gham','singers':'Lata Mangeshkar'},
    {'title':'Say Shava Shava','singers':'Udit Narayan, Kavita Krishnamurthy'},
    {'title':'Suraj Hua Madham','singers':'Sonu Nigam, Alka Yagnik'},
    {'title':'You Are My Soniya','singers':'Sonu Nigam, Alka Yagnik'},
    {'title':'Bole Chudiyan','singers':'Udit Narayan, Kavita Krishnamurthy, Sonu Nigam, Alka Yagnik'},
    {'title':'Deewana Hai Dekho','singers':'Udit Narayan, Alka Yagnik'},
  ]},
  {'year':2002,'movie':'Devdas','composer':'Ismail Darbar','songs':[
    {'title':'Dola Re Dola','singers':'Kavita Krishnamurthy, Shreya Ghoshal'},
    {'title':'Maar Daala','singers':'Kavita Krishnamurthy'},
    {'title':'Silsila Ye Chaahat Ka','singers':'Udit Narayan, Kavita Krishnamurthy'},
    {'title':'Bairi Piya','singers':'Shreya Ghoshal'},
    {'title':'Chalak Chalak','singers':'Udit Narayan, Vinod Rathod'},
    {'title':'Hamesha Tumko Chaha','singers':'Udit Narayan, Alka Yagnik'},
  ]},
  {'year':2002,'movie':'Saathiya','composer':'A.R. Rahman','songs':[
    {'title':'O Humdum Suniyo Re','singers':'Shankar Mahadevan, Sadhana Sargam'},
    {'title':'Chupke Se','singers':'Sadhana Sargam'},
    {'title':'Ek Tu Hi Hai','singers':'Udit Narayan'},
    {'title':'Saathiya','singers':'Sonu Nigam'},
    {'title':'Dholna','singers':'Mahalakshmi Iyer'},
  ]},
  {'year':2003,'movie':'Kal Ho Naa Ho','composer':'Shankar-Ehsaan-Loy','songs':[
    {'title':'Kal Ho Naa Ho','singers':'Sonu Nigam'},
    {'title':'Kuch To Hua Hai','singers':'Sonu Nigam, Shreya Ghoshal'},
    {'title':'Pretty Woman','singers':'Shankar Mahadevan'},
    {'title':"It's the Time to Disco",'singers':'Shankar Mahadevan, KK, Shaan'},
    {'title':'Mahi Ve','singers':'Hariharan, Lata Mangeshkar'},
  ]},
  {'year':2003,'movie':'Chalte Chalte','composer':'Jatin-Lalit','songs':[
    {'title':'Chalte Chalte','singers':'Sonu Nigam'},
    {'title':'Tere Naam','singers':'Sonu Nigam'},
    {'title':'Main Hoon Na','singers':'Udit Narayan, Alka Yagnik'},
    {'title':'Tumhe Jo Maine Dekha','singers':'Sonu Nigam, Alka Yagnik'},
  ]},
  {'year':2003,'movie':'Koi... Mil Gaya','composer':'Rajesh Roshan','songs':[
    {'title':'Idhar Chala Main Udhar Chala','singers':'Udit Narayan, Alka Yagnik'},
    {'title':"Haila Haila (It's Magic)",'singers':'Lucky Ali'},
    {'title':'Koi Mil Gaya','singers':'Udit Narayan, Alka Yagnik'},
    {'title':'You Are My Love','singers':'Udit Narayan'},
  ]},
  {'year':2004,'movie':'Musafir','composer':'Vishal-Shekhar, Anand Raj Anand','songs':[
    {'title':'Ishq Kabhi Kario Na (Flea Market Trance Mix)','singers':'Sunidhi Chauhan'},
    {'title':'Saaki (Psychedelic Insomnia Mix)','singers':'Sukhwinder Singh, Sunidhi Chauhan'},
    {'title':'Door Se Paas (Missy in the Pool Mix)','singers':'KK'},
    {'title':'Rabba (Agony And Ecstasy Mix)','singers':'Krishna Beura'},
    {'title':'Tez Dhaar (Sex on Wheels Mix)','singers':'Sanjay Dutt'},
    {'title':'Ishq Kabhi Kario Na (Paradiso Mix)','singers':'Sukhwinder Singh'},
    {'title':'Ishq Samunder (Back To Life Mix)','singers':'Sunidhi Chauhan, Anand Raj Anand'},
    {'title':'Rama Re (The Boys Are Back Mix)','singers':'Zubeen Garg, Shaan, Sanjay Dutt'},
    {'title':'Rabba (Kinky in Ibiza Mix)','singers':'Richa Sharma'},
    {'title':'Rabba (Farewell To Sadness Mix)','singers':'Richa Sharma'},
    {'title':'Sun Suniyo (Anjuna Laguna Mix)','singers':'Hema Sardesai'},
    {'title':"Tez Dhaar (Billa's Journey Mix)",'singers':'Sanjay Dutt'},
    {'title':'Phir Na Kehna (Crazy in Zanzibar Mix)','singers':'Kumar Sanu, Sunidhi Chauhan'},
    {'title':'Ek Dil Ne (Casa Brittona Mix)','singers':'Kunal Ganjawala, Shreya Ghoshal'},
    {'title':'Rabba (Kiss of Death Mix)','singers':'Sukhwinder Singh'},
    {'title':'Yaar Mangyasi (Eternal Moment Mix)','singers':'Sonu Nigam'},
    {'title':'Mahi Ve (Sleep With Destiny Mix)','singers':'Zubeen Garg, Sukhwinder Singh, Richa Sharma'},
  ]},
]

def esc_js(s):
    return s.replace('\\', '\\\\').replace("'", "\\'")

def album_to_js(a):
    songs = ',\n      '.join(
        "{ title: '%s', singers: '%s' }" % (esc_js(s['title']), esc_js(s['singers']))
        for s in a['songs']
    )
    return "  {\n    year: %d,\n    movie: '%s',\n    composer: '%s',\n    songs: [\n      %s,\n    ],\n  }" % (
        a['year'], esc_js(a['movie']), esc_js(a.get('composer', '')), songs
    )

out = []
out.append('// Bollywood Nostalgia — song data')
out.append('// 2000-2010: Wikipedia film lists + JioSaavn')
out.append('// To extend: append album objects before the closing ];')
out.append('')
out.append('const DATA = [')

for a in hardcoded:
    out.append(album_to_js(a) + ',')

scraped_count = 0
for a in scraped:
    if a['movie'] in already_have or not a.get('songs'):
        continue
    out.append(album_to_js(a) + ',')
    scraped_count += 1

out.append('];')

content = '\n'.join(out)
with open('C:/Users/azad/pandora/rstudio/cool/songs/data.js', 'w', encoding='utf-8') as f:
    f.write(content)

size_kb = os.path.getsize('C:/Users/azad/pandora/rstudio/cool/songs/data.js') // 1024
print(f'data.js written: {len(hardcoded)} hardcoded + {scraped_count} scraped = {len(hardcoded)+scraped_count} total albums, {size_kb} KB')
