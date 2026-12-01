"""Selected work homepage and supporting project/community stories."""
import re
from html import escape
from community_events import EVENTS, photo_position


CALM_THUMB = '''<div class="calm-thumbnail" role="img" aria-label="Actual CalmingMoments Apple Watch intervention screen and iPhone device-pairing screen"><span class="thumb-label">CalmingMoments · Study interfaces</span><div class="device-pair"><div class="watch-crop"><img src="/assets/calmingmoments-system-original.png" alt="" width="1828" height="1052" loading="eager" fetchpriority="high" decoding="async"></div><div class="phone-crop"><img src="/assets/calmingmoments-system-original.png" alt="" width="1828" height="1052" loading="eager" fetchpriority="high" decoding="async"></div></div><span class="thumb-caption">Heartbeat-like haptics, delivered through the watch</span></div>'''


def small_studies():
    cards = [
        ('speaker-vases','speaker-vase-clear.jpg','A working speaker inside a transparent laser-cut flower vase','Material reuse · Two iterations','Speaker vases','An old speaker becomes two flower vases: a reused casing with crocheted leaves, and a transparent enclosure with a working speaker.','Crochet · 2D laser cutting · Assembly'),
        ('weather-outfit','weather-outfit-cold.jpg','A small display showing the weather and a warm outfit','Ubiquitous computing · Course prototype','What should I wear?','A connected display that retrieves the local weather and recommends an outfit.','Connected display · Weather data · Interface design'),
        ('posture-headband','posture-headband-original.png','The posture headband worn in the hair','Wearable design · Physical prototype','Posture headband','A clip-on headband prototype designed to detect slouching and provide haptic feedback.','Form factor · Hardware layout'),
        ('ewaste-jewelry','ewaste-jewelry-original.jpg','Jewelry made from discarded electronic components','Jewelry design · Material reuse','E-waste jewelry','Clips, pins, and jewelry made from discarded keyboard keys and circuit boards.','Jewelry design · Reuse · Fabrication'),
    ]
    content=''
    for slug,img,alt,meta,title,desc,skills in cards:
        course_name, professor = ('Designing with E-Waste', 'Wendy Ju') if slug in ('speaker-vases', 'ewaste-jewelry') else ('Ubiquitous Computing', 'Tanzeem Choudhury')
        course = f'<p class="study-skills">{course_name} · Professor {professor}</p>'
        content+=f'''<article class="study-card"><a href="/{slug}.html"><div class="study-image {slug}"><img src="/assets/{img}" alt="{alt}" loading="lazy"></div><div class="study-copy"><p class="meta">{meta}</p><h3>{title}</h3><p>{desc}</p><p class="study-skills">{skills}</p>{course}<span class="detail-link">View project</span></div></a></article>'''
    return f'''<section class="small-studies" id="studies"><div class="section-head"><div><h2>Prototypes &amp; Craft</h2></div><p>Wearables, small devices, and repurposed electronics.</p></div><div class="study-grid">{content}</div></section>'''


def community_preview_photos(event):
    photos = event['photos']
    title = escape(event['title'], quote=True)
    url = event.get('url', f'/{event["slug"]}.html')
    link_attrs = ' target="_blank" rel="noopener noreferrer"' if 'url' in event else ''
    labels = [f'Watch {title} on Instagram' if 'url' in event else f'Explore {title}: photo {i+1} of {len(photos)}' for i in range(len(photos))]
    slides = ''.join(f'''<a class="community-slide-photo" data-community-photo href="{url}"{link_attrs} aria-label="{labels[i]}"{'' if i==0 else ' hidden'}><img src="/assets/{photo}" alt="{escape(caption, quote=True)}" style="object-position:{photo_position(photo)}" loading="lazy"></a>''' for i, (photo, caption) in enumerate(photos))
    controls = f'''<div class="community-photo-controls" data-photo-controls hidden><button type="button" data-photo-prev aria-label="Previous photo of {title}">Previous</button><p class="community-photo-status" aria-live="polite" aria-atomic="true">Photo 1 of {len(photos)}</p><button type="button" data-photo-next aria-label="Next photo of {title}">Next</button></div>''' if len(photos)>1 else ''
    return f'''<div class="community-photo-gallery" data-community-photos role="group" aria-label="{title} photos"{(' aria-roledescription="carousel" tabindex="0"' if len(photos)>1 else '')}><div class="community-photo-stage">{slides}</div>{controls}</div>'''


def community_preview():
    events = {event['slug']: event for event in EVENTS}
    short_titles = {'display-summit': 'DIS:PLAY', 'campus-flea-market': 'Flea market'}
    selected = [(event['slug'], short_titles.get(event['slug'], event['title'])) for event in EVENTS]
    slides, choices = [], []
    for i, (slug, label) in enumerate(selected):
        event = events[slug]
        url = event.get('url', f'/{slug}.html')
        external = 'url' in event
        link_attrs = ' target="_blank" rel="noopener noreferrer"' if external else ''
        action = 'Watch on Instagram' if external else 'Learn more'
        link_label = f'Watch {event["title"]} on Instagram' if external else f'Learn more about {event["title"]}'
        slides.append(f'''<article class="community-slide {slug}" id="community-{slug}" data-community-slide role="group" aria-roledescription="slide" aria-label="{i+1} of {len(selected)}: {escape(event['title'], quote=True)}">{community_preview_photos(event)}<div class="community-slide-copy"><p class="eyebrow">{escape(event['role'])}</p><h3>{escape(event['title'])}</h3><p>{escape(event['intro'])}</p><a class="text-link" href="{url}"{link_attrs} aria-label="{escape(link_label, quote=True)}">{action}</a></div></article>''')
        choices.append(f'''<button type="button" data-community-select="{i}" aria-controls="community-{slug}" aria-pressed="{'true' if i==0 else 'false'}">{label}</button>''')
    return f'''<section class="community community-home" id="community" aria-labelledby="community-title"><div class="wrap"><div class="section-head"><div><h2 id="community-title">Community</h2></div><a class="text-link" href="/community.html">All community work</a></div><div class="community-carousel" role="region" aria-roledescription="carousel" aria-label="Community highlights" tabindex="0"><div class="community-choices" aria-label="Choose a community highlight" data-community-controls hidden>{''.join(choices)}</div><div class="community-stage">{''.join(slides)}</div><div class="community-carousel-controls" data-community-controls hidden><p class="community-status" aria-live="polite" aria-atomic="true">1 of {len(selected)} · Knitting circles</p><div class="community-navigation"><button type="button" data-community-prev aria-label="Previous community highlight">Previous</button><button type="button" data-community-next aria-label="Next community highlight">Next</button></div></div></div></div></section>'''


def write_homepage(home, page, out):
    # Preserve existing project descriptions and credits while changing hierarchy.
    cards = re.findall(r'<article class="project[^>]*>.*?</article>',home,re.S)
    assert len(cards)==7, f'Expected seven existing projects, found {len(cards)}'
    cards=[c.replace('class="project featured"','class="project"') for c in cards]
    start=home.index('<div class="work-grid">')+len('<div class="work-grid">')
    end=home.index('</div></section></div>',start)
    # CalmingMoments leads, followed by Sun Club and the remaining case studies.
    chosen=[cards[i] for i in [1,0,2,4,3]]
    chosen[0]=chosen[0].replace('class="project"','class="project featured"',1)
    for j,c in enumerate(chosen):
        if 'View CalmingMoments' in c:
            c=re.sub(r'<a class="project-visual calming-system".*?</a>', '<a class="project-visual calm-card" href="/calmingmoments.html" aria-label="View CalmingMoments">'+CALM_THUMB+'</a>',c, count=1,flags=re.S)
        chosen[j]=c
    result=home[:start]+'\n'.join(chosen)+home[end:]
    result=result.replace('</div></section></div>','</div></section>'+small_studies()+'</div>',1)
    result=re.sub(r'<section class="community" id="community">.*?</section>',community_preview(),result,count=1,flags=re.S)
    result=result.replace('I’m a researcher and designer working on wearable health technology and human–AI interaction. I study how people use these systems and design physical devices for everyday use.','I study how wearable and AI systems fit into everyday life, with a focus on wellbeing, human judgment, and control. My work combines field studies, qualitative analysis, and physical prototyping.')
    out.joinpath('index.html').write_text(page('Research & Design',result,'Kim Dang’s research and design in wearable health technology, human–AI interaction, and everyday objects.'))

    # Preserve existing bookmarks while keeping a single homepage.
    redirect='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Selected work | Kim Dang</title><link rel="canonical" href="/"><script>window.location.replace('/' + window.location.search + window.location.hash);</script><meta http-equiv="refresh" content="0;url=/"></head><body><p><a href="/">View Kim Dang’s selected work</a></p></body></html>'''
    for filename in ('design.html','research.html'):
        out.joinpath(filename).write_text(redirect)

