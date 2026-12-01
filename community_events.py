"""Community index and accessible photo galleries, using event-specific images."""
from html import escape

DISPLAY_RECAP='https://www.linkedin.com/posts/cornell-creative-tech_a-month-later-were-still-buzzing-from-the-activity-7472733091569152000-hpP7'
DISPLAY_REEL='https://www.instagram.com/beweirdatcornell/reel/DbqpqaEzSJo/'
DISPLAY_DESIGN_WEEK='https://nycxdesign.org/events/dis-play-creative-tech-summit'
ON_MIC_INSTAGRAM='https://www.instagram.com/cornell_tech_on_mic/'
PHOTO_POSITIONS = {
    'knitting-circle.jpg': '50% 0%',
    'knitting-together.jpg': '60% 0%',
    'matcha-social.jpg': '50% 0%',
    'matcha-whisking.jpg': '50% 48%',
    'matcha-guests.jpg': '50% 62%',
    'matcha-drink.jpg': '50% 35%',
    'display-design-panel.jpg': '50% 65%',
    'display-opening.jpg': '50% 65%',
    'flea-market-clothing-rack.jpg': '60% 45%',
    'flea-market-friends.jpg': '50% 58%',
    'flea-market-room.jpg': '50% 65%',
}


def photo_position(name):
    return PHOTO_POSITIONS.get(name, '50% 50%')


EVENTS = [
    dict(slug='knitting-circles', title='Knitting circles', role='Fashion in Tech · Founder & organizer',
         intro='I founded Fashion in Tech at Cornell Tech and organized knitting and crochet circles where students could learn, make things, and meet one another.',
         story='At one gathering, a participant brought his own keyboard and played while others worked on their projects.',
         photos=[
             ('knitting-circle.jpg','Students learning and making together around a table of yarn.'),
             ('knitting-together.jpg','Sharing a laugh while working on crochet projects.'),
             ('knitting-keyboard.jpg','A participant brought his own keyboard to accompany the gathering.'),
             ('knitting-friends.jpg','Taking a break from making together.'),
             ('knitting-detail.jpg','A closer look at a work in progress.'),
             ('knitting-table.jpg','Students working around the shared table.'),
             ('knitting-music.jpg','Live music alongside the knitting and crochet projects.'),
             ('knitting-keyboard-window.jpg','Playing by the window during the gathering.'),
             ('knitting-materials.jpg','Yarn, tools, and snacks on the shared table.'),
             ('knitting-room.jpg','The knitting circle gathered at Cornell Tech.'),
         ]),
    dict(slug='display-summit', title='DIS:PLAY Creative Tech Summit', role='Operations Lead · Co-organizer · Cornell Tech · May 13, 2026',
         intro='I helped organize DIS:PLAY at Cornell Tech as Operations Lead. Officially part of NYCxDESIGN, New York City’s Design Week, the summit brought together people working across design, technology, and the arts.',
         story='The day included hands-on workshops, panels, keynotes, creative studio networking, and demos across fashion, film, music, and design.',
         photos=[
             ('display-design-panel.jpg','The “Creativity at Work and After Hours” panel at DIS:PLAY.'),
             ('display-opening.jpg','Opening remarks and attendees at Cornell Tech.'),
             ('display-fashion-workshop.jpg','A fashion and technology workshop exploring creative tools with FLORA.'),
             ('display-vibecoding.jpg','A workshop on vibecoding, self-expression, and software as art.'),
             ('display-music-panel.jpg','The Music × Tech panel: “What’s Real Right Now?”'),
             ('display-matcha.jpg','Preparing matcha during DIS:PLAY.'),
             ('display-recap-workshop.jpg','Attendees working together during a workshop. Still from the official @beweirdatcornell recap.'),
             ('display-recap-conversation.jpg','Conversation between sessions. Still from the official @beweirdatcornell recap.'),
         ]),
    dict(slug='campus-flea-market', title='Campus flea market', role='Fashion in Tech · Club event',
         intro='A Fashion in Tech flea market where Cornell Tech students could meet and pass on clothes and accessories. The aim was to build community through reuse and encourage buying less.',
         story='', photos=[
             ('flea-market-clothing-rack.jpg','Secondhand dresses on the rack at the Fashion in Tech flea market.'),
             ('flea-market-friends.jpg','Gathering around the clothing racks at the campus flea market.'),
             ('flea-market-room.jpg','Clothing racks and tables set up for the campus flea market.'),
             ('flea-market-table.jpg','Clothes and accessories laid out for the flea market.'),
         ]),
    dict(slug='cornell-tech-on-mic', title='Cornell Tech On Mic', role='Campus interviews',
         intro='A campus interview channel featuring student projects, fashion, opinions, and everyday life at Cornell Tech.',
         story='', photos=[('on-mic.jpg','Cornell Tech On Mic Instagram posts featuring campus interviews, student projects, and events.')], url=ON_MIC_INSTAGRAM),
    dict(slug='matcha-social', title='Matcha social', role='Host · In collaboration with the Wellness Room',
         intro='I hosted a matcha social with the Wellness Room, a space offering physical therapy and chiropractic care. The collaboration encouraged students to look after their physical health after stressful periods.',
         story='',
         photos=[
             ('matcha-whisking.jpg','Whisking matcha for guests at the social.'),
             ('matcha-guests.jpg','A group photo with guests at the Wellness Room.'),
             ('matcha-drink.jpg','A freshly prepared matcha latte at the social.'),
             ('matcha-setup.jpg','The matcha station, with tea, milk, syrup, and preparation tools.'),
             ('matcha-snacks.jpg','Snacks served alongside the matcha.'),
         ]),
]


def carousel(event):
    photos=event['photos']
    if not photos: return ''
    slides=''.join(f'''<figure class="gallery-slide" id="slide-{i+1}" role="group" aria-roledescription="slide" aria-label="{i+1} of {len(photos)}"{'' if i==0 else ' hidden'}><a href="/assets/{name}" target="_blank" rel="noopener noreferrer" aria-label="Open photo {i+1} at full size"><img src="/assets/{name}" alt="{escape(caption,quote=True)}" loading="{'eager' if i==0 else 'lazy'}"></a><figcaption>{caption}</figcaption></figure>''' for i,(name,caption) in enumerate(photos))
    controls=''
    if len(photos)>1:
        thumbs=''.join(f'<button type="button" class="gallery-thumb" data-slide="{i}" aria-label="Show photo {i+1}: {escape(caption,quote=True)}" aria-pressed="{str(i==0).lower()}"><img src="/assets/{name}" alt="" loading="lazy"></button>' for i,(name,caption) in enumerate(photos))
        controls=f'''<div class="gallery-controls"><button type="button" data-gallery-prev aria-label="Previous photo">Previous</button><p class="gallery-status" aria-live="polite" aria-atomic="true">Photo 1 of {len(photos)}</p><button type="button" data-gallery-next aria-label="Next photo">Next</button></div><div class="gallery-thumbs" aria-label="Choose a photo">{thumbs}</div>'''
    return f'''<section class="event-gallery" aria-label="{escape(event['title'])} photos" aria-roledescription="carousel" tabindex="0"><div class="gallery-stage">{slides}</div>{controls}</section>'''


def write_events(page,out):
    cards=''
    for event in EVENTS:
        slug=event['slug']
        external = 'url' in event
        url = event.get('url', f'/{slug}.html')
        link_attrs = ' target="_blank" rel="noopener noreferrer"' if external else ''
        visual=f'<img src="/assets/{event["photos"][0][0]}" alt="{escape(event["photos"][0][1],quote=True)}" style="object-position:{photo_position(event["photos"][0][0])}" loading="lazy">'
        action='Watch on Instagram' if external else 'View event'
        cards+=f'''<article class="event-card {'channel-card' if external else ''}" id="{slug}"><a href="{url}"{link_attrs}>{visual}<div class="event-card-copy"><p class="eyebrow">{event['role']}</p><h2>{event['title']}</h2><p>{event['intro']}</p><span class="text-link">{action}</span></div></a></article>'''
        if external:
            continue
        extra=''
        if slug=='display-summit':
            extra=f'''<div class="event-source-links"><a class="text-link" href="{DISPLAY_DESIGN_WEEK}" target="_blank" rel="noopener noreferrer">Official NYCxDESIGN listing</a><a class="text-link" href="{DISPLAY_REEL}" target="_blank" rel="noopener noreferrer">Watch the event recap</a><a class="text-link" href="{DISPLAY_RECAP}" target="_blank" rel="noopener noreferrer">Meet the organizing team</a></div>'''
        story=f'<p class="event-story">{event["story"]}</p>' if event['story'] else ''
        content=f'''<main id="main" class="wrap event-page"><div class="case-header"><a class="back" href="/community.html">All community events</a><div class="eyebrow">{event['role']}</div><h1>{event['title']}</h1><p class="case-deck">{event['intro']}</p>{story}{extra}</div>{carousel(event)}<div class="event-back"><a class="text-link" href="/community.html">All community events</a></div></main>'''
        out.joinpath(slug+'.html').write_text(page(event['title'],content,event['intro']))
    content=f'''<main id="main" class="wrap community-page"><div class="case-header"><a class="back" href="/#community">Back to portfolio</a><h1>Community</h1><p class="case-deck">I founded Fashion in Tech at Cornell Tech, where I organized knitting circles and a campus flea market. My community work also includes the DIS:PLAY summit, campus interviews, and a matcha social.</p></div><div class="event-grid">{cards}</div></main>'''
    out.joinpath('community.html').write_text(page('Community',content,'Knitting circles, DIS:PLAY, the Fashion in Tech flea market, Cornell Tech On Mic, and a matcha social.'))
