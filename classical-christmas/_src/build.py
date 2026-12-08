import base64
img = base64.b64encode(open('cover.jpg','rb').read()).decode()
links = [
 ("Spotify","Play","https://open.spotify.com/album/3VAX3f8fdwSI2HD988zEbw"),
 ("Apple Music","Play","https://music.apple.com/us/album/a-classical-christmas-holiday-favorites-for-solo-piano/6839400291"),
 ("YouTube Music","Play","https://music.youtube.com/playlist?list=OLAK5uy_mBCvjoNJn5kd0cJdROn1auXM59Ai9ovkE"),
 ("YouTube","Watch","https://nschaumann.com/classical-christmas/youtube/"),
 ("Amazon Music","Play","https://music.amazon.com/albums/B0HSWM7YKP"),
 ("Tidal","Play","https://listen.tidal.com/album/582408367"),
 ("Pandora","Play","https://www.pandora.com/AL:71486113"),
 ("Deezer","Play","https://www.deezer.com/album/1155809641"),
 ("Qobuz","Play","https://www.qobuz.com/us-en/album/a-classical-christmas-holiday-favorites-for-solo-piano-deseret-music-nathan-schaumann/lbdnb19u6ptej"),
 ("iHeartRadio","Play","https://www.iheart.com/artist/deseret-music-nathan-schaumann-41544502/albums/a-classical-christmas-holiday-favorites-for-solo-piano-450656514/"),
 ("SoundCloud","Play","https://soundcloud.com/deseretmusic-music/sets/a-classical-christmas-holiday"),
 ("Anghami","Play","https://play.anghami.com/album/1105682498"),
 ("iTunes Store","Buy","https://music.apple.com/us/album/a-classical-christmas-holiday-favorites-for-solo-piano/6839400291?app=itunes"),
 ("Amazon MP3","Buy","https://www.amazon.com/dp/B0HSWM7YKP"),
 ("Deseret Book","Buy","https://www.deseretbook.com/product/P6106119.html"),
]
tracks = ["Joy to the World","Little Baby in a Manger","Jesus, Hold Me in Your Arms","He Is Born, the Divine Christ Child","The First Noel / O Holy Night","In the Bleak Midwinter","Picture a Christmas","Hark! The Herald Angels Sing","The Huron Carol","The Christmas Song"]
import re
LOGO = {
 "Spotify":("spotify","1DB954"),"Apple Music":("applemusic","FA243C"),"YouTube Music":("youtubemusic","FF0000"),
 "YouTube":("youtube","FF0000"),"Amazon Music":("amazonmusic","25D1DA"),"Tidal":("tidal","000000"),
 "Pandora":("pandora","224099"),"Deezer":("deezer","A238FF"),"Qobuz":("qobuz.png",None),
 "iHeartRadio":("iheartradio","C6002B"),"SoundCloud":("soundcloud","FF5500"),"Anghami":("anghami.png",None),
 "iTunes Store":("itunes","FB5BC5"),"Amazon MP3":("amazon","FF9900"),"Deseret Book":("deseretbook.png",None),
}
def logo(n):
    f,c = LOGO[n]
    if f.endswith('.png'):
        b = base64.b64encode(open('logos/'+f,'rb').read()).decode()
        return f'<img class="logo" src="data:image/png;base64,{b}" alt="">'
    svg = open(f'logos/{f}.svg').read()
    svg = re.sub(r'<title>.*?</title>','',svg).replace('<svg ','<svg aria-hidden="true" fill="#fff" ',1)
    return f'<span class="logo{" big" if f in ("amazonmusic","iheartradio") else ""}" style="background:#{c}">{svg}</span>'
SHORT={"iTunes Store":"iTunes","Amazon MP3":"Amazon"}
def tile(n,u): return f'<li><a href="{u}" target="_blank" rel="noopener" title="{n}">{logo(n)}<span class="svc">{SHORT.get(n,n)}</span></a></li>'
listen = "\n".join(tile(n,u) for n,a,u in links if a!="Buy")
buy = "\n".join(tile(n,u) for n,a,u in links if a=="Buy")
rows = f'<section class="group"><h2>LISTEN</h2><ul class="grid">{listen}</ul></section>\n<section class="group"><h2>BUY</h2><ul class="grid">{buy}</ul></section>'
trk = "\n".join(f'<li>{t}</li>' for t in tracks)
html = open('template.html').read().replace('%%IMG%%',img).replace('%%LINKS%%',rows).replace('%%TRACKS%%',trk)
open('index.html','w').write(html)

# Public copy for nschaumann.com/classical-christmas/ (full document, home link, OG tags, visitor counter)
import pathlib
SITE = pathlib.Path.home()/"Claude Projects Github/Public/nathanschaumann.github.io/classical-christmas"
SITE.mkdir(exist_ok=True)
head = '''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="Listen to A Classical Christmas: Holiday Favorites for Solo Piano by Nathan Schaumann on Spotify, Apple Music, YouTube and more.">
<meta property="og:title" content="A Classical Christmas: Holiday Favorites for Solo Piano">
<meta property="og:description" content="Solo piano Christmas album by Nathan Schaumann. Listen everywhere.">
<meta property="og:image" content="https://nschaumann.com/classical-christmas/cover.jpg">
<meta property="og:url" content="https://nschaumann.com/classical-christmas/">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg">
<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)} body{margin:0} img{max-width:100%}
nav.home-link{font:13px/1.4 system-ui,-apple-system,sans-serif} nav.home-link a{color:var(--muted);text-decoration:none;padding:9px 0;display:inline-block} nav.home-link a:hover{color:var(--gold-hi)}</style>
'''
counter = open(pathlib.Path.home()/"Claude Projects Github/Public/nathanschaumann.github.io/index.html").read()
counter = counter[counter.index('<script>/* visitor counter'):]
counter = counter[:counter.index('</script>')+9]
page = html.replace('<main class="wrap">','<main class="wrap">\n  <nav class="home-link"><a href="https://nschaumann.com/music/">← All Projects</a></nav>',1)
(SITE/"index.html").write_text(head + page + "\n" + counter + "\n</head>" * 0 + "</html>\n")
import shutil; shutil.copy("cover.jpg", SITE/"cover.jpg")

# /youtube/ hop: direct youtube.com links from the page open nothing in Nathan's Chrome (2026-12-02); a same-site page that forwards works
YT = "https://www.youtube.com/playlist?list=OLAK5uy_mBCvjoNJn5kd0cJdROn1auXM59Ai9ovkE"
(SITE/"youtube").mkdir(exist_ok=True)
(SITE/"youtube"/"index.html").write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>A Classical Christmas on YouTube</title>
<meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={YT}"><script>location.replace("{YT}")</script></head>
<body style="background:#140d08;color:#f3e6cf;font:15px system-ui;padding:24px"><a href="{YT}" style="color:#e9b866">Open on YouTube</a></body></html>
''')
