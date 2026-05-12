"""
Seed data for the designboom mock website.
Populates the database with sample categories and articles.
"""

from models import get_db, init_db


def seed_database():
    """Seed the database with sample data."""
    conn = get_db()
    cursor = conn.cursor()

    # Categories matching designboom's main sections
    categories = [
        ('architecture', 'architecture', 'Architecture news, projects and interviews from around the world'),
        ('art', 'art', 'Art installations, exhibitions, and creative works'),
        ('design', 'design', 'Product design, industrial design, and furniture'),
        ('technology', 'technology', 'Technology innovations, gadgets, and digital design'),
        ('interiors', 'interiors', 'Interior design, residential and commercial spaces'),
        ('urban-environment', 'urban environment', 'Urban planning, landscape architecture and public spaces'),
    ]

    for slug, name, description in categories:
        cursor.execute(
            "INSERT OR IGNORE INTO categories (slug, name, description) VALUES (?, ?, ?)",
            (slug, name, description)
        )

    # Sample articles
    articles = [
        # Architecture articles
        {
            'title': 'BIG unveils spiraling tower wrapped in greenery for shenzhen bay headquarters',
            'slug': 'big-spiraling-tower-shenzhen-bay',
            'category': 'architecture',
            'content': '''<p>Bjarke Ingels Group (BIG) has revealed its design for a new headquarters building in Shenzhen Bay, China. The spiraling tower rises 218 meters above the waterfront, wrapped in cascading terraces of greenery that blur the boundary between architecture and landscape.</p>
<p>The building features a twisted form that rotates 90 degrees from base to top, creating unique floor plates on every level while maximizing views of Shenzhen Bay. The green terraces provide outdoor spaces for the building's occupants on every floor, contributing to the structure's environmental performance by reducing heat gain and improving air quality.</p>
<p>'We wanted to create a building that feels like a vertical park,' says Bjarke Ingels, founder and creative director of BIG. 'The spiraling form allows us to create a continuous garden that wraps around the building, connecting every floor to nature.'</p>
<p>The project includes office spaces, retail areas, and a public observation deck at the top floor. Construction is expected to begin in late 2026, with completion scheduled for 2029.</p>''',
            'excerpt': 'BIG reveals its design for a spiraling headquarters tower in Shenzhen Bay wrapped in cascading green terraces.',
            'image_url': 'https://picsum.photos/seed/big-tower/1200/800',
            'author': 'designboom team',
            'connections': 1247,
            'created_at': '2026-05-12 08:00:00',
            'is_featured': 1,
            'is_editors_pick': 0,
        },
        {
            'title': 'kengo kuma completes timber-clad cultural center nestled into japanese hillside',
            'slug': 'kengo-kuma-timber-cultural-center-japan',
            'category': 'architecture',
            'content': '''<p>Kengo Kuma and Associates has completed a cultural center in rural Japan that integrates seamlessly into the surrounding hillside landscape. The building uses locally sourced timber throughout its structure and cladding, creating a warm, natural atmosphere that resonates with the wooded setting.</p>
<p>The center houses a 400-seat auditorium, exhibition galleries, workshops, and a community library. Its stepped profile follows the natural contour of the hill, with each level featuring expansive glazing that frames views of the surrounding forest and valley below.</p>
<p>The timber structure employs a unique interlocking joint system inspired by traditional Japanese woodworking techniques, allowing the building to be assembled without metal fasteners in key structural elements. This approach not only reduces the carbon footprint but also celebrates regional craftsmanship.</p>''',
            'excerpt': 'Kengo Kuma completes a hillside cultural center using locally sourced timber and traditional Japanese joinery techniques.',
            'image_url': 'https://picsum.photos/seed/kuma-cultural/1200/800',
            'author': 'designboom team',
            'connections': 893,
            'created_at': '2026-05-11 14:30:00',
            'is_featured': 1,
            'is_editors_pick': 1,
        },
        {
            'title': 'MVRDV transforms abandoned factory into vibrant mixed-use complex in rotterdam',
            'slug': 'mvrdv-factory-mixed-use-rotterdam',
            'category': 'architecture',
            'content': '''<p>Dutch architecture firm MVRDV has completed the transformation of an abandoned industrial factory in Rotterdam into a vibrant mixed-use development. The project preserves the original brick shell of the factory while inserting a series of colorful, modular housing units and creative workspaces within and around the historic structure.</p>
<p>The development includes 120 residential units, co-working spaces, a food hall, a rooftop garden, and a public courtyard. The original factory's steel trusses and sawtooth roof have been retained and restored, serving as the backbone for the new insertions.</p>
<p>Each housing module is finished in a different color from a carefully curated palette, creating a lively patchwork effect when viewed from outside. The modules range from compact studios to three-bedroom family units, all designed to maximize natural light and cross-ventilation.</p>''',
            'excerpt': 'MVRDV converts a derelict Rotterdam factory into a colorful mixed-use complex with housing, workspaces, and a food hall.',
            'image_url': 'https://picsum.photos/seed/mvrdv-factory/1200/800',
            'author': 'designboom team',
            'connections': 756,
            'created_at': '2026-05-11 10:00:00',
            'is_featured': 1,
            'is_editors_pick': 0,
        },
        {
            'title': 'zaha hadid architects reveals sinuous bridge design connecting two mountain peaks in norway',
            'slug': 'zaha-hadid-bridge-norway-mountains',
            'category': 'architecture',
            'content': '''<p>Zaha Hadid Architects has unveiled its design for a pedestrian bridge in Norway that will connect two mountain peaks separated by a deep glacial valley. The sinuous structure spans 280 meters and rises to a maximum height of 120 meters above the valley floor.</p>
<p>The bridge features a flowing, organic form inspired by the natural curves of the Norwegian fjord landscape. Its deck gently twists and undulates, creating varying perspectives for visitors as they cross. At the midpoint, the deck widens into a cantilevered viewing platform that offers panoramic views of the surrounding mountains and fjords.</p>
<p>Constructed from weathering steel and reinforced concrete, the bridge is designed to withstand the extreme weather conditions of the Norwegian mountains, including heavy snow loads and high winds. The weathering steel will develop a rust-like patina over time, helping the structure blend with the natural rock faces.</p>''',
            'excerpt': 'Zaha Hadid Architects designs a 280-meter sinuous pedestrian bridge connecting two Norwegian mountain peaks.',
            'image_url': 'https://picsum.photos/seed/zha-bridge/1200/800',
            'author': 'designboom team',
            'connections': 1834,
            'created_at': '2026-05-10 16:00:00',
            'is_featured': 1,
            'is_editors_pick': 1,
        },
        {
            'title': 'renzo piano designs floating museum for venice lagoon with transparent underwater galleries',
            'slug': 'renzo-piano-floating-museum-venice',
            'category': 'architecture',
            'content': '''<p>Renzo Piano Building Workshop has designed a floating museum for the Venice lagoon that features partially submerged galleries offering visitors views into the underwater world. The museum, commissioned to house a collection of contemporary art focused on climate change and rising sea levels, makes a poignant statement about Venice's relationship with water.</p>
<p>The structure consists of a series of interconnected pontoons supporting lightweight timber-and-glass pavilions above the waterline, while below, reinforced glass galleries extend into the lagoon. These underwater spaces allow visitors to view art while surrounded by the aquatic environment of the lagoon.</p>''',
            'excerpt': 'Renzo Piano designs a partially submerged floating museum for Venice with underwater galleries.',
            'image_url': 'https://picsum.photos/seed/piano-venice/1200/800',
            'author': 'designboom team',
            'connections': 2103,
            'created_at': '2026-05-10 09:00:00',
            'is_featured': 1,
            'is_editors_pick': 0,
        },
        {
            'title': 'tadao ando completes concrete meditation pavilion surrounded by water in south korea',
            'slug': 'tadao-ando-meditation-pavilion-korea',
            'category': 'architecture',
            'content': '''<p>Tadao Ando has completed a serene meditation pavilion in the South Korean countryside, characterized by the architect's signature use of smooth exposed concrete and carefully orchestrated natural light. The pavilion sits at the center of a shallow reflecting pool, accessible only by a narrow walkway that reinforces the sense of passage from the everyday world into a contemplative space.</p>
<p>The structure is composed of two intersecting concrete volumes: a tall, narrow chapel-like space with a vertical slot window that frames the sky, and a lower, horizontal volume that opens through floor-to-ceiling glass onto the water. The interplay of solid concrete walls and carefully placed openings creates a constantly changing pattern of light and shadow throughout the day.</p>''',
            'excerpt': 'Tadao Ando completes a concrete meditation pavilion set within a reflecting pool in the South Korean countryside.',
            'image_url': 'https://picsum.photos/seed/ando-pavilion/1200/800',
            'author': 'designboom team',
            'connections': 1456,
            'created_at': '2026-05-09 12:00:00',
            'is_featured': 0,
            'is_editors_pick': 1,
        },
        {
            'title': 'foster + partners reveals plans for zero-carbon airport terminal in riyadh',
            'slug': 'foster-partners-zero-carbon-airport-riyadh',
            'category': 'architecture',
            'content': '''<p>Foster + Partners has revealed its design for a zero-carbon airport terminal in Riyadh, Saudi Arabia. The terminal is designed to handle 120 million passengers annually while producing no net carbon emissions through a combination of solar energy, passive cooling strategies, and innovative material choices.</p>
<p>The roof of the terminal is covered with an integrated solar array that generates more electricity than the building consumes, with excess energy fed back into the grid. The building's form is optimized for natural ventilation, reducing the need for mechanical cooling in the desert climate.</p>''',
            'excerpt': 'Foster + Partners designs a zero-carbon airport terminal in Riyadh powered entirely by solar energy.',
            'image_url': 'https://picsum.photos/seed/foster-airport/1200/800',
            'author': 'designboom team',
            'connections': 987,
            'created_at': '2026-05-09 08:00:00',
            'is_featured': 0,
            'is_editors_pick': 0,
        },

        # Design articles
        {
            'title': 'muji launches modular micro-living furniture collection for compact urban apartments',
            'slug': 'muji-modular-micro-living-furniture',
            'category': 'design',
            'content': '''<p>Japanese lifestyle brand MUJI has launched a new modular furniture collection specifically designed for micro-apartments under 30 square meters. The collection, called 'compact life,' features pieces that serve multiple functions and can be reconfigured to adapt to different daily activities.</p>
<p>The centerpiece of the collection is a modular shelving system that can transform from a room divider into a desk, a dining table, or a bed frame, depending on the configuration of its hinged panels. Each component is made from sustainably sourced beech wood and connects without tools using a proprietary snap-fit joint system.</p>
<p>Other pieces in the collection include a stackable stool-table hybrid, a wall-mounted folding desk with integrated storage, and a rolling kitchen island that doubles as a serving cart. All pieces are available in MUJI's signature natural beech and walnut finishes.</p>''',
            'excerpt': 'MUJI unveils a transformable furniture collection designed for micro-apartments under 30 square meters.',
            'image_url': 'https://picsum.photos/seed/muji-modular/1200/800',
            'author': 'designboom team',
            'connections': 654,
            'created_at': '2026-05-12 06:00:00',
            'is_featured': 0,
            'is_editors_pick': 1,
        },
        {
            'title': 'nendo designs transparent toaster that lets you watch bread brown in real time',
            'slug': 'nendo-transparent-toaster',
            'category': 'design',
            'content': '''<p>Japanese design studio nendo has created a transparent toaster with heat-resistant borosilicate glass walls that allow users to watch their bread as it toasts. The design addresses the common frustration of over- or under-toasting by making the browning process fully visible.</p>
<p>The toaster uses infrared heating elements positioned behind narrow ceramic strips, creating an even toasting pattern while leaving most of the glass surface clear for viewing. A minimal control dial on the base adjusts temperature, while a small LED indicator signals when the desired level of browning has been reached.</p>''',
            'excerpt': 'Nendo creates a see-through toaster with borosilicate glass walls for visual browning control.',
            'image_url': 'https://picsum.photos/seed/nendo-toaster/1200/800',
            'author': 'designboom team',
            'connections': 1123,
            'created_at': '2026-05-11 07:00:00',
            'is_featured': 0,
            'is_editors_pick': 0,
        },
        {
            'title': 'ronan & erwan bouroullec unveil kinetic chandelier that moves with air currents',
            'slug': 'bouroullec-kinetic-chandelier',
            'category': 'design',
            'content': '''<p>French designers Ronan and Erwan Bouroullec have created a kinetic chandelier for Italian lighting brand Flos that responds to natural air currents in a room. The chandelier consists of hundreds of thin aluminum petals suspended on ultra-fine stainless steel wires, creating a cloud-like form that gently shifts and shimmers with the slightest movement of air.</p>
<p>Each petal is finished with a dichroic coating that shifts between warm gold and cool blue depending on the viewing angle, adding another layer of visual dynamism. Integrated LED modules hidden within the suspension hardware cast a warm, diffused light through the metallic canopy.</p>''',
            'excerpt': 'The Bouroullec brothers design an air-responsive kinetic chandelier with dichroic aluminum petals for Flos.',
            'image_url': 'https://picsum.photos/seed/bouroullec-chandelier/1200/800',
            'author': 'designboom team',
            'connections': 876,
            'created_at': '2026-05-10 11:00:00',
            'is_featured': 0,
            'is_editors_pick': 0,
        },
        {
            'title': 'IKEA and teenage engineering collaborate on a flat-pack modular synthesizer',
            'slug': 'ikea-teenage-engineering-synthesizer',
            'category': 'design',
            'content': '''<p>IKEA has partnered with Swedish audio brand Teenage Engineering to create a flat-pack modular synthesizer that brings music-making into the home as affordably and accessibly as flat-pack furniture. The SYMFONISK Synth, priced at just 79 EUR, comes in a flat cardboard box and can be assembled in under 30 minutes without tools.</p>
<p>The synthesizer features a 25-key keyboard, built-in speaker, and a modular patch bay that allows users to experiment with different sound-shaping configurations. Additional expansion modules covering effects, sampling, and sequencing will be sold separately starting at 19 EUR each.</p>''',
            'excerpt': 'IKEA and Teenage Engineering team up to create an affordable flat-pack modular synthesizer for the home.',
            'image_url': 'https://picsum.photos/seed/ikea-synth/1200/800',
            'author': 'designboom team',
            'connections': 2341,
            'created_at': '2026-05-09 15:00:00',
            'is_featured': 0,
            'is_editors_pick': 0,
        },
        {
            'title': 'dieter rams-inspired desk organizer is 3D printed from recycled ocean plastic',
            'slug': 'dieter-rams-desk-organizer-ocean-plastic',
            'category': 'design',
            'content': '''<p>A new desk organizer inspired by the design principles of Dieter Rams has been produced using 3D printing with filament made from 100% recycled ocean plastic. The collection, created by Berlin-based studio Circular Works, includes a pen holder, cable management tray, phone stand, and modular drawer unit.</p>
<p>Each piece features the clean geometric forms and restrained color palette associated with Rams' work at Braun, finished in matte white, warm grey, and black. The 3D printing process uses a large-format pellet extruder that can process recycled plastic granules directly, eliminating the need to first produce filament spools.</p>''',
            'excerpt': 'A Dieter Rams-inspired desk organizer set is 3D printed from recycled ocean plastic by Berlin studio Circular Works.',
            'image_url': 'https://picsum.photos/seed/rams-organizer/1200/800',
            'author': 'designboom team',
            'connections': 534,
            'created_at': '2026-05-08 10:00:00',
            'is_featured': 0,
            'is_editors_pick': 0,
        },

        # Art articles
        {
            'title': 'teamlab opens permanent immersive exhibition inside converted salt mine in germany',
            'slug': 'teamlab-immersive-exhibition-salt-mine',
            'category': 'art',
            'content': '''<p>Japanese art collective teamLab has opened a permanent immersive exhibition inside a converted salt mine in central Germany. The exhibition, titled 'Subterranea,' uses the mine's vast underground chambers as canvases for large-scale projected artworks that respond to visitors' movements and touch.</p>
<p>The exhibition spans three kilometers of underground tunnels and chambers, each hosting different interactive installations. The natural salt crystal walls of the mine create unique reflective and refractive effects that amplify the projected imagery, producing an ethereal quality impossible to achieve in conventional gallery spaces.</p>''',
            'excerpt': 'teamLab transforms an abandoned German salt mine into a permanent three-kilometer immersive art experience.',
            'image_url': 'https://picsum.photos/seed/teamlab-mine/1200/800',
            'author': 'designboom team',
            'connections': 1876,
            'created_at': '2026-05-12 05:00:00',
            'is_featured': 0,
            'is_editors_pick': 0,
        },
        {
            'title': 'olafur eliasson installs giant artificial sun inside tate modern turbine hall',
            'slug': 'olafur-eliasson-artificial-sun-tate',
            'category': 'art',
            'content': '''<p>Danish-Icelandic artist Olafur Eliasson has returned to Tate Modern's Turbine Hall with a new installation featuring a massive artificial sun that shifts through a full day's cycle of light every hour. The work, titled 'Compressed Days,' invites visitors to experience the passage of an entire day in sixty minutes.</p>
<p>The artificial sun is a disc measuring 12 meters in diameter, composed of hundreds of individually addressable LED panels that can reproduce the full spectrum of natural sunlight, from the warm amber of dawn to the cool blue of midday and the deep orange of sunset. A mirrored ceiling doubles the apparent height of the space and creates the illusion of an infinite sky.</p>''',
            'excerpt': 'Olafur Eliasson returns to Tate Modern with a 12-meter artificial sun that compresses an entire day into one hour.',
            'image_url': 'https://picsum.photos/seed/eliasson-sun/1200/800',
            'author': 'designboom team',
            'connections': 2456,
            'created_at': '2026-05-11 13:00:00',
            'is_featured': 0,
            'is_editors_pick': 0,
        },
        {
            'title': 'ai-generated sculpture garden opens in desert outside marrakech',
            'slug': 'ai-sculpture-garden-marrakech',
            'category': 'art',
            'content': '''<p>A sculpture garden featuring works generated by artificial intelligence and fabricated by robotic arms has opened in the desert outside Marrakech, Morocco. The garden contains 40 large-scale sculptures created by feeding AI systems with data about the region's geological formations, traditional Moroccan geometric patterns, and the organic forms of desert flora.</p>
<p>Each sculpture was generated through a collaborative process between the AI system and a team of human artists who curated, refined, and selected the final forms for fabrication. The sculptures are made from a custom sand-concrete composite that incorporates local Saharan sand, giving them a warm ochre tone that harmonizes with the desert landscape.</p>''',
            'excerpt': 'An AI-generated sculpture garden with 40 robotic-fabricated works opens in the Moroccan desert outside Marrakech.',
            'image_url': 'https://picsum.photos/seed/ai-sculpture/1200/800',
            'author': 'designboom team',
            'connections': 1234,
            'created_at': '2026-05-10 07:00:00',
            'is_featured': 0,
            'is_editors_pick': 0,
        },
        {
            'title': 'banksy unveils underwater mural visible only at low tide on english coast',
            'slug': 'banksy-underwater-mural-english-coast',
            'category': 'art',
            'content': '''<p>An artwork attributed to Banksy has appeared on a sea wall along the English coast, designed so that the complete image is only visible during the lowest tides. The mural depicts a child building a sandcastle that mirrors the shape of a nearby demolished housing estate, with rising water lines painted at various heights to show projected sea level rise over the coming decades.</p>
<p>The work uses marine-grade paint that maintains its vibrancy underwater, meaning that at high tide, only the upper portion of the image remains visible. A QR code stenciled nearby links to a time-lapse video showing the mural appearing and disappearing with the tides over several days.</p>''',
            'excerpt': 'A new Banksy mural on the English coast reveals its full image only at low tide, commenting on sea level rise.',
            'image_url': 'https://picsum.photos/seed/banksy-mural/1200/800',
            'author': 'designboom team',
            'connections': 3421,
            'created_at': '2026-05-09 09:00:00',
            'is_featured': 0,
            'is_editors_pick': 0,
        },

        # Technology articles
        {
            'title': 'MIT researchers develop self-healing concrete that repairs its own cracks using embedded bacteria',
            'slug': 'mit-self-healing-concrete-bacteria',
            'category': 'technology',
            'content': '''<p>Researchers at MIT have developed a new type of concrete that can autonomously repair its own cracks using bacteria embedded during the mixing process. The bacteria, a specially engineered strain of Bacillus subtilis, remain dormant within the concrete matrix until a crack forms and exposes them to water and air.</p>
<p>Once activated, the bacteria produce calcium carbonate (limestone) as a metabolic byproduct, which fills and seals the crack. In laboratory tests, cracks up to 0.8mm wide were fully sealed within 28 days, restoring the concrete's original compressive strength. The bacteria can survive in the dormant state for over 200 years, matching the expected lifespan of modern concrete structures.</p>''',
            'excerpt': 'MIT develops concrete with embedded bacteria that activate when cracks form, producing limestone to self-heal damage.',
            'image_url': 'https://picsum.photos/seed/mit-concrete/1200/800',
            'author': 'designboom team',
            'connections': 1567,
            'created_at': '2026-05-12 04:00:00',
            'is_featured': 0,
            'is_editors_pick': 0,
        },
        {
            'title': 'samsung unveils rollable laptop screen that expands from 13 to 17 inches',
            'slug': 'samsung-rollable-laptop-screen',
            'category': 'technology',
            'content': '''<p>Samsung Display has unveiled a prototype laptop featuring a rollable OLED screen that can expand from 13 inches to 17 inches with the press of a button. The display uses Samsung's latest flexible OLED technology, rolling out from a hidden compartment behind the main screen like a scroll unfurling.</p>
<p>In its compact 13-inch mode, the laptop is slim and portable enough for commuting and travel. When more screen real estate is needed, the user activates the expansion mechanism, and the screen smoothly extends to 17 inches within three seconds, providing a large workspace for creative professionals and multitaskers.</p>''',
            'excerpt': 'Samsung shows a laptop prototype with a rollable OLED display that extends from 13 to 17 inches on demand.',
            'image_url': 'https://picsum.photos/seed/samsung-rollable/1200/800',
            'author': 'designboom team',
            'connections': 2890,
            'created_at': '2026-05-11 09:00:00',
            'is_featured': 0,
            'is_editors_pick': 0,
        },
        {
            'title': 'boston dynamics robot learns to navigate construction sites and deliver materials autonomously',
            'slug': 'boston-dynamics-construction-robot',
            'category': 'technology',
            'content': '''<p>Boston Dynamics has demonstrated a new capability for its Atlas robot: autonomously navigating active construction sites to deliver materials to workers. The robot uses a combination of LiDAR, stereo cameras, and machine learning to map and traverse the chaotic, constantly changing environment of a building under construction.</p>
<p>In demonstration videos, Atlas is shown carrying bundles of rebar, boxes of fasteners, and power tools through partially built structures, climbing temporary stairs, stepping over debris, and even ducking under low scaffolding. The robot can carry loads of up to 25 kilograms and operates for approximately four hours on a single charge.</p>''',
            'excerpt': 'Boston Dynamics demonstrates Atlas navigating construction sites to autonomously deliver materials to workers.',
            'image_url': 'https://picsum.photos/seed/bd-construction/1200/800',
            'author': 'designboom team',
            'connections': 3245,
            'created_at': '2026-05-10 14:00:00',
            'is_featured': 0,
            'is_editors_pick': 0,
        },
        {
            'title': 'transparent solar panels achieve 10% efficiency, making solar windows commercially viable',
            'slug': 'transparent-solar-panels-windows',
            'category': 'technology',
            'content': '''<p>A research team at the University of Michigan has achieved a breakthrough in transparent solar cell technology, reaching 10% energy conversion efficiency while maintaining 70% visible light transparency. This milestone makes solar windows commercially viable for the first time, potentially turning every glass surface in a building into a power source.</p>
<p>The technology uses organic photovoltaic materials that selectively absorb ultraviolet and near-infrared light while allowing visible light to pass through. The transparent cells can be applied as a thin coating to existing glass, or manufactured as part of new window panels.</p>''',
            'excerpt': 'Transparent solar cells reach 10% efficiency at 70% transparency, making solar-generating windows commercially viable.',
            'image_url': 'https://picsum.photos/seed/solar-windows/1200/800',
            'author': 'designboom team',
            'connections': 1789,
            'created_at': '2026-05-09 11:00:00',
            'is_featured': 0,
            'is_editors_pick': 0,
        },

        # Interiors articles
        {
            'title': 'aesop opens new store in kyoto designed entirely from recycled japanese paper',
            'slug': 'aesop-store-kyoto-recycled-paper',
            'category': 'interiors',
            'content': '''<p>Australian skincare brand Aesop has opened a new store in Kyoto, Japan, with interiors constructed almost entirely from washi, a traditional Japanese paper made from plant fibers. Designed by Osaka-based studio Simplicity, the store transforms the ancient material into a contemporary retail environment.</p>
<p>Walls are lined with layers of hand-made washi in varying thicknesses and opacities, creating a translucent, softly glowing atmosphere when backlit. Display shelving is constructed from compressed washi boards, strong enough to support the weight of Aesop's glass product bottles while maintaining the delicate aesthetic of paper.</p>''',
            'excerpt': 'Aesop opens a Kyoto store built from traditional washi paper, blending Japanese craft with contemporary retail design.',
            'image_url': 'https://picsum.photos/seed/aesop-kyoto/1200/800',
            'author': 'designboom team',
            'connections': 987,
            'created_at': '2026-05-11 16:00:00',
            'is_featured': 0,
            'is_editors_pick': 0,
        },
        {
            'title': 'studio shamshiri transforms 1970s los angeles bungalow into layered bohemian retreat',
            'slug': 'studio-shamshiri-la-bungalow',
            'category': 'interiors',
            'content': '''<p>Los Angeles-based Studio Shamshiri has completed the renovation of a 1970s bungalow in the hills above Silver Lake, transforming it into a richly layered bohemian retreat that blends mid-century architecture with global textiles and handcrafted furnishings.</p>
<p>The designers removed non-original partitions to restore the open flow of the original floor plan, then added warmth and texture through terracotta floor tiles from Mexico, hand-plastered lime-wash walls, and vintage Moroccan rugs. Sliding glass doors throughout the house were refurbished to strengthen the connection between interior spaces and the lush garden.</p>''',
            'excerpt': 'Studio Shamshiri renovates a 1970s Silver Lake bungalow into a richly textured bohemian retreat.',
            'image_url': 'https://picsum.photos/seed/shamshiri-bungalow/1200/800',
            'author': 'designboom team',
            'connections': 645,
            'created_at': '2026-05-10 13:00:00',
            'is_featured': 0,
            'is_editors_pick': 0,
        },

        # Urban environment articles
        {
            'title': 'copenhagen completes world\'s largest urban rooftop farm spanning 12 city blocks',
            'slug': 'copenhagen-rooftop-farm-urban',
            'category': 'urban-environment',
            'content': '''<p>Copenhagen has completed what it claims is the world's largest connected urban rooftop farm, spanning 12 city blocks in the Nordhavn district. The project links the rooftops of residential buildings, offices, and commercial spaces with lightweight walkways, creating a continuous 60,000 square meter agricultural landscape above the city streets.</p>
<p>The farm produces vegetables, herbs, and fruits using a combination of soil-based raised beds and hydroponic systems, supplying an estimated 8% of the district's fresh produce needs. Rainwater collection systems integrated into the rooftop structures provide irrigation, while composting stations process organic waste from the buildings below.</p>''',
            'excerpt': 'Copenhagen opens a 60,000 sqm rooftop farm spanning 12 city blocks, producing 8% of the district\'s fresh produce.',
            'image_url': 'https://picsum.photos/seed/copenhagen-farm/1200/800',
            'author': 'designboom team',
            'connections': 1432,
            'created_at': '2026-05-11 11:00:00',
            'is_featured': 0,
            'is_editors_pick': 0,
        },
        {
            'title': 'mexico city transforms 10-lane highway into linear park and cycling corridor',
            'slug': 'mexico-city-highway-linear-park',
            'category': 'urban-environment',
            'content': '''<p>Mexico City has completed the first phase of an ambitious project to transform a 10-lane elevated highway into a linear park and cycling corridor stretching 8 kilometers through the city center. The project, which reclaims one of the city's most polluting and congested infrastructure elements, replaces asphalt with gardens, cycling paths, pedestrian walkways, and community spaces.</p>
<p>The former highway deck has been planted with over 50,000 native plants and trees, creating a continuous green ribbon above the city. Rainwater filtration gardens along the edges clean stormwater before it enters the municipal system, while shaded seating areas and playgrounds provide recreational spaces for surrounding neighborhoods.</p>''',
            'excerpt': 'Mexico City converts a 10-lane elevated highway into an 8km linear park with cycling paths and native gardens.',
            'image_url': 'https://picsum.photos/seed/mexico-park/1200/800',
            'author': 'designboom team',
            'connections': 2156,
            'created_at': '2026-05-10 08:00:00',
            'is_featured': 0,
            'is_editors_pick': 0,
        },
        # Additional articles to reach 30+
        {
            'title': 'herzog & de meuron transforms former brewery into mixed-use cultural hub in berlin',
            'slug': 'herzog-de-meuron-brewery-cultural-hub-berlin',
            'category': 'architecture',
            'content': '<p>Swiss architecture firm Herzog & de Meuron has completed the adaptive reuse of a former brewery complex in Berlin, transforming it into a vibrant mixed-use cultural hub that preserves the industrial heritage of the site.</p><p>The project retains the original brick facades and steel structures while introducing contemporary glass and timber interventions. The complex now houses galleries, artist studios, co-working spaces, a boutique hotel, and a rooftop restaurant with panoramic city views.</p><p>The architects carefully balanced preservation and innovation, using sustainable materials throughout the new additions. Solar panels on the roof provide a significant portion of the complex energy needs, while rainwater harvesting systems irrigate the extensive courtyard gardens.</p>',
            'excerpt': 'Herzog & de Meuron transforms a historic Berlin brewery into a cultural destination.',
            'image_url': 'https://picsum.photos/seed/hdm-brewery/1200/800',
            'author': 'designboom team',
            'connections': 892,
            'created_at': '2026-05-09 14:00:00',
            'is_featured': 0,
            'is_editors_pick': 0,
        },
        {
            'title': 'teamlab opens permanent immersive digital art museum in abu dhabi',
            'slug': 'teamlab-immersive-museum-abu-dhabi',
            'category': 'art',
            'content': '<p>Japanese art collective teamLab has opened its largest permanent installation to date in Abu Dhabi. The immersive digital art museum spans over 17,000 square meters and features works that respond in real-time to visitor movement and presence.</p><p>The museum includes a series of interconnected environments where digital projections create ever-changing landscapes of light, color, and sound. Visitors walk through cascading waterfalls, fields of flowers that bloom and scatter, and oceans populated by digital marine life.</p><p>The Abu Dhabi location was designed in collaboration with local architects who drew inspiration from the region natural landscapes, incorporating elements of desert dunes, oasis gardens, and coastal horizons into the digital environments.</p>',
            'excerpt': 'teamLab opens its biggest permanent digital art space in Abu Dhabi with 17,000 sqm of immersive environments.',
            'image_url': 'https://picsum.photos/seed/teamlab-abudhabi/1200/800',
            'author': 'designboom team',
            'connections': 1534,
            'created_at': '2026-05-08 10:00:00',
            'is_featured': 0,
            'is_editors_pick': 1,
        },
        {
            'title': 'muji launches modular micro-home that ships flat and assembles in three days',
            'slug': 'muji-modular-micro-home-flat-pack',
            'category': 'design',
            'content': '<p>MUJI has unveiled its latest venture into architecture with a modular micro-home designed to ship flat and assemble in just three days. The prefabricated dwelling targets young professionals and remote workers seeking affordable, minimal living spaces.</p><p>The structure measures 32 square meters and features MUJIs signature clean aesthetic with natural wood interiors, integrated storage solutions, and large windows that flood the space with natural light. The modular system allows owners to connect multiple units for expanded living space.</p><p>Priced at under $50,000, the micro-home includes kitchen, bathroom, sleeping area, and a dedicated workspace. All materials are sustainably sourced, and the unit achieves passive house energy standards through superior insulation and cross-ventilation design.</p>',
            'excerpt': 'MUJI reveals a flat-pack micro-home that assembles in three days for under $50,000.',
            'image_url': 'https://picsum.photos/seed/muji-microhome/1200/800',
            'author': 'designboom team',
            'connections': 2891,
            'created_at': '2026-05-07 16:00:00',
            'is_featured': 0,
            'is_editors_pick': 0,
        },
        {
            'title': 'boston dynamics unveils humanoid robot that can navigate construction sites autonomously',
            'slug': 'boston-dynamics-humanoid-construction-robot',
            'category': 'technology',
            'content': '<p>Boston Dynamics has revealed its latest humanoid robot specifically designed for construction site applications. The robot can carry heavy materials, navigate rough terrain, and work alongside human construction workers safely.</p><p>Equipped with advanced LiDAR sensors and AI-powered navigation, the robot can autonomously map construction environments and plan optimal routes for material transport. Its dexterous hands can grip tools, turn valves, and perform basic assembly tasks.</p><p>The company says the robot can operate for up to 8 hours on a single charge and is capable of carrying loads up to 25 kilograms while traversing stairs, ramps, and uneven ground. Early pilot programs with major construction firms are set to begin later this year.</p>',
            'excerpt': 'Boston Dynamics shows a humanoid robot built for autonomous navigation of construction sites.',
            'image_url': 'https://picsum.photos/seed/bd-robot-construction/1200/800',
            'author': 'designboom team',
            'connections': 3210,
            'created_at': '2026-05-06 09:00:00',
            'is_featured': 0,
            'is_editors_pick': 0,
        },
        {
            'title': 'snohetta designs floating sauna for arctic norway that harvests energy from ocean currents',
            'slug': 'snohetta-floating-sauna-arctic-norway',
            'category': 'architecture',
            'content': '<p>Snohetta has unveiled its design for a floating sauna in the waters of northern Norway that combines traditional Scandinavian bathing culture with cutting-edge ocean energy harvesting technology.</p><p>The circular timber structure floats on a platform anchored to the seabed and features a central sauna room surrounded by a viewing deck with panoramic views of the fjord landscape. Beneath the waterline, turbines harvest energy from tidal currents to heat the sauna and power its systems.</p><p>The project is part of a larger initiative to promote sustainable tourism in Arctic Norway while showcasing how marine renewable energy can power small-scale architectural interventions in remote locations.</p>',
            'excerpt': 'Snohetta designs a floating sauna in Arctic Norway powered by ocean current energy.',
            'image_url': 'https://picsum.photos/seed/snohetta-sauna/1200/800',
            'author': 'designboom team',
            'connections': 1876,
            'created_at': '2026-05-05 12:00:00',
            'is_featured': 0,
            'is_editors_pick': 0,
        },
        {
            'title': 'ikea collaborates with teenage engineering on portable modular speaker system',
            'slug': 'ikea-teenage-engineering-speaker-system',
            'category': 'design',
            'content': '<p>IKEA and Teenage Engineering have joined forces once again, this time producing a portable modular speaker system that combines Swedish design sensibility with cutting-edge audio engineering.</p><p>The collection features three stackable speaker modules that can be used individually or combined for a multi-channel audio experience. Each module features a distinct color and acoustic profile, allowing users to customize their sound setup.</p><p>Built from recycled ocean plastic and sustainable wood composites, the speakers embody both brands commitment to environmental responsibility. The system connects via Bluetooth 5.3 and offers up to 20 hours of battery life per module.</p>',
            'excerpt': 'IKEA and Teenage Engineering release stackable modular speakers made from recycled ocean plastic.',
            'image_url': 'https://picsum.photos/seed/ikea-te-speaker/1200/800',
            'author': 'designboom team',
            'connections': 1456,
            'created_at': '2026-05-04 15:00:00',
            'is_featured': 0,
            'is_editors_pick': 0,
        },
        {
            'title': 'japanese artist creates massive land art installation visible from space in mongolian steppe',
            'slug': 'japanese-artist-land-art-mongolia',
            'category': 'art',
            'content': '<p>Japanese environmental artist Motoi Yamamoto has created a monumental land art installation in the Mongolian steppe that can be seen from satellite imagery. The work spans over 2 kilometers and uses natural pigments derived from local minerals.</p><p>The installation consists of a series of concentric spirals that reference both Japanese zen garden patterns and traditional Mongolian nomadic symbols. The work was created over six months with the help of local communities and is designed to slowly dissolve back into the landscape over the coming years.</p><p>The project aims to draw attention to the ecological fragility of the steppe ecosystem while celebrating the intersection of Japanese and Mongolian artistic traditions.</p>',
            'excerpt': 'A massive land art installation in the Mongolian steppe spans 2 kilometers and is visible from space.',
            'image_url': 'https://picsum.photos/seed/land-art-mongolia/1200/800',
            'author': 'designboom team',
            'connections': 967,
            'created_at': '2026-05-03 11:00:00',
            'is_featured': 0,
            'is_editors_pick': 0,
        },
        {
            'title': 'apple unveils spatial computing glasses that project interfaces onto any surface',
            'slug': 'apple-spatial-computing-glasses',
            'category': 'technology',
            'content': '<p>Apple has announced its next generation of spatial computing technology: lightweight glasses that project interactive interfaces onto any surface in the users environment. The device weighs just 85 grams and looks nearly indistinguishable from regular prescription eyewear.</p><p>Using advanced waveguide display technology and a custom Apple silicon chip, the glasses can overlay digital information onto the physical world with unprecedented clarity. Users can pin apps to walls, project keyboards onto desks, and view 3D models floating in mid-air.</p><p>The glasses integrate seamlessly with existing Apple ecosystem devices and feature all-day battery life through a compact external battery pack that clips to clothing. The device is expected to launch in select markets later this year.</p>',
            'excerpt': 'Apple reveals lightweight spatial computing glasses that project digital interfaces onto physical surfaces.',
            'image_url': 'https://picsum.photos/seed/apple-spatial/1200/800',
            'author': 'designboom team',
            'connections': 4521,
            'created_at': '2026-05-02 08:00:00',
            'is_featured': 0,
            'is_editors_pick': 0,
        },
        {
            'title': 'MAD architects completes cloudlike museum hovering above ancient chinese village',
            'slug': 'mad-architects-cloud-museum-china',
            'category': 'architecture',
            'content': '<p>MAD Architects, led by Ma Yansong, has completed a museum that appears to float like a cloud above an ancient village in rural China. The organic, white-clad structure hovers on slender supports, creating a striking contrast with the traditional vernacular architecture below.</p><p>The museum houses a collection of contemporary Chinese art and local historical artifacts. Its fluid form was achieved through advanced parametric design and construction techniques, with the building skin composed of thousands of custom-fabricated aluminum panels.</p><p>Despite its futuristic appearance, the museum was designed with deep respect for the surrounding village. The elevated form preserves the original street pattern and allows natural light to filter through to the spaces below. Local craftspeople were involved in the interior finishing, incorporating traditional techniques into the contemporary spaces.</p>',
            'excerpt': 'MAD Architects completes a cloud-shaped museum that floats above a traditional Chinese village.',
            'image_url': 'https://picsum.photos/seed/mad-cloud-museum/1200/800',
            'author': 'designboom team',
            'connections': 2103,
            'created_at': '2026-05-01 14:00:00',
            'is_featured': 0,
            'is_editors_pick': 1,
        },
        {
            'title': 'nendo redesigns tokyo subway wayfinding system with minimalist color-coded approach',
            'slug': 'nendo-tokyo-subway-wayfinding',
            'category': 'design',
            'content': '<p>Japanese design studio nendo has completed a comprehensive redesign of the Tokyo Metro wayfinding system. The new approach replaces cluttered signage with a clean, color-coded system that guides passengers intuitively through the citys complex subway network.</p><p>The system uses a continuous colored line on station walls and floors that passengers simply follow to reach their platform. Each line corresponds to a subway route, and intersections between lines are marked with clear directional indicators.</p><p>The redesign also includes a new series of station furniture, ticket gates, and information displays, all following nendos signature minimalist aesthetic. The rollout has begun at major interchange stations and will expand across the entire network over the next two years.</p>',
            'excerpt': 'nendo redesigns Tokyo subway navigation with a minimalist color-coded wayfinding system.',
            'image_url': 'https://picsum.photos/seed/nendo-subway/1200/800',
            'author': 'designboom team',
            'connections': 1789,
            'created_at': '2026-04-30 10:00:00',
            'is_featured': 0,
            'is_editors_pick': 0,
        },
    ]

    for article in articles:
        cursor.execute('''
            INSERT INTO articles (title, slug, category, content, excerpt, image_url, author, connections, created_at, is_featured, is_editors_pick)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            article['title'],
            article['slug'],
            article['category'],
            article['content'],
            article['excerpt'],
            article['image_url'],
            article['author'],
            article['connections'],
            article['created_at'],
            article['is_featured'],
            article['is_editors_pick'],
        ))

    conn.commit()
    conn.close()


if __name__ == '__main__':
    init_db()
    seed_database()
    print('Database seeded successfully.')
