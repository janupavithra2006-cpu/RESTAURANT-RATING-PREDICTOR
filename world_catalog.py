"""
Global comprehensive directory containing countries, top cities, default localities,
coordinates, and ISO country codes across the world.
Used for predicting ratings for restaurants situated anywhere globally.
"""

WORLD_COUNTRIES_DATA = {
    "Afghanistan": {
        "code": 93, "currency": "Dollar($)",
        "cities": {
            "Kabul": {"lat": 34.5553, "lon": 69.2075, "localities": ["Wazir Akbar Khan", "Shar-e Naw", "Karte Seh", "Macrorayan", "Kala-e Fathullah", "Downtown"]},
            "Herat": {"lat": 34.3529, "lon": 62.2040, "localities": ["City Center", "Darwaza-e Qandahar", "Bagh-e Dasht"]},
            "Mazar-i-Sharif": {"lat": 36.7061, "lon": 67.1108, "localities": ["Rawza Square", "Balkh Gate", "Central District"]}
        }
    },
    "Albania": {
        "code": 355, "currency": "Dollar($)",
        "cities": {
            "Tirana": {"lat": 41.3275, "lon": 19.8187, "localities": ["Blloku", "Skanderbeg Square", "Pazari i Ri", "Komuna e Parisit", "Kombinat"]},
            "Durres": {"lat": 41.3230, "lon": 19.4414, "localities": ["Beach Promenade", "Port Area", "Currila"]},
            "Vlore": {"lat": 40.4667, "lon": 19.4897, "localities": ["Lungomare", "Old Town", "Uji i Ftohte"]}
        }
    },
    "Algeria": {
        "code": 213, "currency": "Dollar($)",
        "cities": {
            "Algiers": {"lat": 36.7538, "lon": 3.0588, "localities": ["Hydra", "El Biar", "Didouche Mourad", "Bab El Oued", "Casbah", "Sidi Yahia"]},
            "Oran": {"lat": 35.6987, "lon": -0.6349, "localities": ["Front de Mer", "Akid Lotfi", "Canastel", "Medina Jdida"]},
            "Constantine": {"lat": 36.3650, "lon": 6.6147, "localities": ["El Kantara", "Belouizdad", "Sidi Mabrouk"]}
        }
    },
    "Argentina": {
        "code": 54, "currency": "Dollar($)",
        "cities": {
            "Buenos Aires": {"lat": -34.6037, "lon": -58.3816, "localities": ["Palermo Soho", "Palermo Hollywood", "Recoleta", "San Telmo", "Puerto Madero", "Belgrano", "Almagro"]},
            "Cordoba": {"lat": -31.4201, "lon": -64.1888, "localities": ["Nueva Cordoba", "Guemes", "Centro", "Cerro de las Rosas"]},
            "Mendoza": {"lat": -32.8895, "lon": -68.8458, "localities": ["Avenida Aristides", "Chacras de Coria", "Plaza Independencia"]},
            "Rosario": {"lat": -32.9587, "lon": -60.6930, "localities": ["Pichincha", "Costanera", "Centro"]}
        }
    },
    "Armenia": {
        "code": 374, "currency": "Dollar($)",
        "cities": {
            "Yerevan": {"lat": 40.1792, "lon": 44.4991, "localities": ["Kentron (Downtown)", "Cascade", "Northern Avenue", "Saryan Street", "Arabkir", "Ajapnyak"]},
            "Gyumri": {"lat": 40.7929, "lon": 43.8465, "localities": ["Kumayri Historic District", "Vardanants Square", "Sayat-Nova"]}
        }
    },
    "Australia": {
        "code": 14, "currency": "Dollar($)",
        "cities": {
            "Sydney": {"lat": -33.8688, "lon": 151.2093, "localities": ["Surry Hills", "CBD", "Bondi Beach", "Newtown", "Darlinghurst", "Paddington", "Barangaroo", "Manly", "Parramatta"]},
            "Melbourne": {"lat": -37.8136, "lon": 144.9631, "localities": ["Fitzroy", "CBD Laneways", "St Kilda", "Carlton", "South Yarra", "Brunswick", "Richmond", "Collingwood"]},
            "Brisbane": {"lat": -27.4698, "lon": 153.0251, "localities": ["Fortitude Valley", "South Bank", "West End", "New Farm", "Paddington", "CBD"]},
            "Perth": {"lat": -31.9505, "lon": 115.8605, "localities": ["Northbridge", "CBD", "Fremantle", "Subiaco", "Mount Lawley", "Leederville"]},
            "Adelaide": {"lat": -34.9285, "lon": 138.6007, "localities": ["North Adelaide", "CBD East End", "Glenelg", "Norwood", "Gouger Street"]},
            "Gold Coast": {"lat": -28.0167, "lon": 153.4000, "localities": ["Surfers Paradise", "Broadbeach", "Burleigh Heads", "Coolangatta", "Mermaid Beach"]},
            "Canberra": {"lat": -35.2809, "lon": 149.1300, "localities": ["Braddon", "Kingston Foreshore", "City Centre", "New Acton", "Manuka"]},
            "Armidale": {"lat": -30.5130, "lon": 151.6667, "localities": ["Central", "East Armidale", "North Hill"]},
            "Auckland": {"lat": -36.8485, "lon": 174.7633, "localities": ["Ponsonby", "CBD", "Britomart", "Parnell"]}
        }
    },
    "Austria": {
        "code": 43, "currency": "Dollar($)",
        "cities": {
            "Vienna": {"lat": 48.2082, "lon": 16.3738, "localities": ["Innere Stadt", "Neubau", "Leopoldstadt", "Naschmarkt", "Spittelberg", "Mariahilf", "Josefstadt"]},
            "Salzburg": {"lat": 47.8095, "lon": 13.0550, "localities": ["Altstadt", "Linzer Gasse", "Andraeviertel", "Maxglan"]},
            "Innsbruck": {"lat": 47.2692, "lon": 11.4041, "localities": ["Old Town (Altstadt)", "Wilten", "Maria-Theresien-Strasse"]},
            "Graz": {"lat": 47.0707, "lon": 15.4395, "localities": ["Innere Stadt", "Lend", "Jakomini", "Gries"]}
        }
    },
    "Azerbaijan": {
        "code": 994, "currency": "Dollar($)",
        "cities": {
            "Baku": {"lat": 40.4093, "lon": 49.8671, "localities": ["Nizami Street (Torgovaya)", "Icherisheher (Old City)", "Baku Boulevard", "Yasamal", "Nasimi", "White City"]}
        }
    },
    "Bahrain": {
        "code": 973, "currency": "Dollar($)",
        "cities": {
            "Manama": {"lat": 26.2285, "lon": 50.5860, "localities": ["Adliya (Block 338)", "Juffair", "Seef District", "Amwaj Islands", "Diplomatic Area", "Saar"]}
        }
    },
    "Bangladesh": {
        "code": 880, "currency": "Dollar($)",
        "cities": {
            "Dhaka": {"lat": 23.8103, "lon": 90.4125, "localities": ["Gulshan 1 & 2", "Banani", "Dhanmondi", "Uttara", "Old Dhaka (Puran Dhaka)", "Bailey Road", "Mirpur", "Bashundhara"]},
            "Chittagong": {"lat": 22.3569, "lon": 91.7832, "localities": ["GEC Circle", "Agrabad", "Nasirabad", "Khulshi", "Panchlaish"]},
            "Sylhet": {"lat": 24.8949, "lon": 91.8687, "localities": ["Zindabazar", "Upashahar", "Kumarpara", "Amberkhana"]}
        }
    },
    "Belgium": {
        "code": 32, "currency": "Dollar($)",
        "cities": {
            "Brussels": {"lat": 50.8503, "lon": 4.3517, "localities": ["Grand Place & Ilot Sacre", "Ixelles / Flagey", "Saint-Gilles", "Sablon", "Sainte-Catherine", "European Quarter", "Chatelain"]},
            "Antwerp": {"lat": 51.2194, "lon": 4.4025, "localities": ["Het Zuid", "Historic Centre", "Zurenborg", "Eilandje"]},
            "Ghent": {"lat": 51.0543, "lon": 3.7174, "localities": ["Patershol", "Graslei & Korenlei", "Vrijdagmarkt"]},
            "Bruges": {"lat": 51.2093, "lon": 3.2247, "localities": ["Markt Square", "Burg", "Ezelstraat"]}
        }
    },
    "Brazil": {
        "code": 30, "currency": "Brazilian Real(R$)",
        "cities": {
            "Sao Paulo": {"lat": -23.5505, "lon": -46.6333, "localities": ["Jardins", "Vila Madalena", "Pinheiros", "Itaim Bibi", "Liberdade", "Moema", "Bela Vista", "Paulista", "Santana"]},
            "Rio de Janeiro": {"lat": -22.9068, "lon": -43.1729, "localities": ["Leblon", "Ipanema", "Copacabana", "Botafogo", "Santa Teresa", "Barra da Tijuca", "Lapa", "Flamengo"]},
            "Brasilia": {"lat": -15.7975, "lon": -47.8919, "localities": ["Asa Sul", "Asa Norte", "Lago Sul", "Lago Norte", "Setor Hoteleiro"]},
            "Salvador": {"lat": -12.9777, "lon": -38.5016, "localities": ["Pelourinho", "Rio Vermelho", "Barra", "Pituba"]},
            "Curitiba": {"lat": -25.4290, "lon": -49.2671, "localities": ["Batel", "Santa Felicidade", "Centro Civico"]}
        }
    },
    "Canada": {
        "code": 37, "currency": "Dollar($)",
        "cities": {
            "Toronto": {"lat": 43.6532, "lon": -79.3832, "localities": ["Yorkville", "King West & Fashion District", "Kensington Market", "Downtown Core", "Queen West", "The Annex", "Distillery District", "Leslieville", "North York", "Chinatown"]},
            "Vancouver": {"lat": 49.2827, "lon": -123.1207, "localities": ["Yaletown", "Gastown", "Kitsilano", "West End", "Mount Pleasant", "Commercial Drive", "Downtown", "Coal Harbour", "Richmond"]},
            "Montreal": {"lat": 45.5017, "lon": -73.5673, "localities": ["Mile End", "Plateau-Mont-Royal", "Old Montreal (Vieux-Montreal)", "Downtown", "Griffintown", "Little Italy", "Saint-Henri"]},
            "Calgary": {"lat": 51.0447, "lon": -114.0719, "localities": ["17th Avenue SW", "Beltline", "Kensington", "Inglewood", "Downtown Core", "Mission"]},
            "Ottawa": {"lat": 45.4215, "lon": -75.6972, "localities": ["ByWard Market", "The Glebe", "Centretown", "Westboro", "Hintonburg"]},
            "Edmonton": {"lat": 53.5461, "lon": -113.4938, "localities": ["Old Strathcona (Whyte Ave)", "Downtown", "Oliver", "Garneau", "124th Street District"]},
            "Quebec City": {"lat": 46.8139, "lon": -71.2080, "localities": ["Vieux-Quebec", "Saint-Roch", "Montcalm", "Petit Champlain"]}
        }
    },
    "Chile": {
        "code": 56, "currency": "Dollar($)",
        "cities": {
            "Santiago": {"lat": -33.4489, "lon": -70.6693, "localities": ["Bellavista", "Lastarria", "Providencia", "Vitacura", "Las Condes", "Nuñoa", "Barrio Italia"]},
            "Valparaiso": {"lat": -33.0472, "lon": -71.6127, "localities": ["Cerro Alegre", "Cerro Concepcion", "El Plan"]},
            "Vina del Mar": {"lat": -33.0245, "lon": -71.5518, "localities": ["Reñaca", "Poblacion Vergara", "Playa Acapulco"]}
        }
    },
    "China": {
        "code": 86, "currency": "Dollar($)",
        "cities": {
            "Shanghai": {"lat": 31.2304, "lon": 121.4737, "localities": ["French Concession", "The Bund", "Jing'an", "Xintiandi", "Lujiazui (Pudong)", "People's Square", "Hongqiao", "Tianzifang"]},
            "Beijing": {"lat": 39.9042, "lon": 116.4074, "localities": ["Sanlitun", "Wangfujing", "Gulou & Nanluoguxiang", "Chaoyang CBD", "Haidian (Zhongguancun)", "798 Art Zone", "Dongcheng"]},
            "Guangzhou": {"lat": 23.1291, "lon": 113.2644, "localities": ["Tianhe CBD", "Zhujiang New Town", "Shamian Island", "Beijing Road", "Yuexiu", "Haizhu"]},
            "Shenzhen": {"lat": 22.5431, "lon": 114.0579, "localities": ["Futian CBD", "Nanshan (Shekou)", "Luohu", "OCT Loft", "Bao'an"]},
            "Chengdu": {"lat": 30.5728, "lon": 104.0668, "localities": ["Chunxi Road & Taikoo Li", "Jinli Street", "Kuanzhai Alley", "Wuhou", "Gaoxin"]},
            "Hong Kong": {"lat": 22.3193, "lon": 114.1694, "localities": ["Central & Soho", "Tsim Sha Tsui", "Causeway Bay", "Mong Kok", "Wan Chai", "Sheung Wan", "Kennedy Town", "Kowloon City"]}
        }
    },
    "Colombia": {
        "code": 57, "currency": "Dollar($)",
        "cities": {
            "Bogota": {"lat": 4.7110, "lon": -74.0721, "localities": ["Zona G (Gourmet)", "Zona T & Rosa", "Usaquen", "La Candelaria", "Chapinero", "Parque 93"]},
            "Medellin": {"lat": 6.2442, "lon": -75.5812, "localities": ["El Poblado & Provenza", "Laureles", "Envigado", "Ciudad del Rio"]},
            "Cartagena": {"lat": 10.3910, "lon": -75.4794, "localities": ["Walled Old City (Centro)", "Getsemani", "Bocagrande", "San Diego"]}
        }
    },
    "Croatia": {
        "code": 385, "currency": "Dollar($)",
        "cities": {
            "Zagreb": {"lat": 45.8150, "lon": 15.9819, "localities": ["Gornji Grad (Upper Town)", "Donji Grad (Lower Town)", "Tkalciceva", "Jarun"]},
            "Dubrovnik": {"lat": 42.6507, "lon": 18.0944, "localities": ["Old Town Stradun", "Ploce", "Lapad", "Gruz"]},
            "Split": {"lat": 43.5081, "lon": 16.4402, "localities": ["Diocletian's Palace", "Riva Promenade", "Bacvice", "Varos"]}
        }
    },
    "Czech Republic": {
        "code": 420, "currency": "Dollar($)",
        "cities": {
            "Prague": {"lat": 50.0755, "lon": 14.4378, "localities": ["Stare Mesto (Old Town)", "Mala Strana (Lesser Town)", "Vinohrady", "Zizkov", "Karlin", "Holesovice", "Nove Mesto"]},
            "Brno": {"lat": 49.1951, "lon": 16.6068, "localities": ["Brno-stred (City Centre)", "Veveri", "Kralovo Pole"]}
        }
    },
    "Denmark": {
        "code": 45, "currency": "Dollar($)",
        "cities": {
            "Copenhagen": {"lat": 55.6761, "lon": 12.5683, "localities": ["Indre By (City Centre)", "Vesterbro & Meatpacking", "Norrebro", "Osterbro", "Christianshavn", "Frederiksberg", "Refshaleoen"]},
            "Aarhus": {"lat": 56.1629, "lon": 10.2039, "localities": ["Latin Quarter", "Frederiksbjerg", "Aarhus Oe"]}
        }
    },
    "Egypt": {
        "code": 20, "currency": "Dollar($)",
        "cities": {
            "Cairo": {"lat": 30.0444, "lon": 31.2357, "localities": ["Zamalek", "Maadi", "New Cairo (Tagamoa)", "Heliopolis", "Downtown Tahrir", "Sheikh Zayed City", "Nasr City", "Mohandessin"]},
            "Alexandria": {"lat": 31.2001, "lon": 29.9187, "localities": ["Corniche", "Gleem Bay", "Stanley", "Smouha", "Montaza", "Mansheya"]},
            "Giza": {"lat": 30.0131, "lon": 31.2089, "localities": ["Al Haram", "Dokki", "Agouza"]}
        }
    },
    "Finland": {
        "code": 358, "currency": "Dollar($)",
        "cities": {
            "Helsinki": {"lat": 60.1699, "lon": 24.9384, "localities": ["Kamppi & City Centre", "Kallio", "Punavuori (Design District)", "Toolo", "Ullanlinna", "Katajanokka"]},
            "Tampere": {"lat": 61.4978, "lon": 23.7610, "localities": ["Keskustori", "Tammela", "Pyynikki"]}
        }
    },
    "France": {
        "code": 33, "currency": "Dollar($)",
        "cities": {
            "Paris": {"lat": 48.8566, "lon": 2.3522, "localities": ["Le Marais (3rd/4th Arr)", "Saint-Germain-des-Pres (6th)", "Montmartre (18th)", "Latin Quarter (5th)", "Champs-Elysees (8th)", "Canal Saint-Martin (10th)", "Bastille & Oberkampf (11th)", "Opera & Madeleine (9th)", "Belleville", "Tour Eiffel (7th)"]},
            "Lyon": {"lat": 45.7640, "lon": 4.8357, "localities": ["Vieux Lyon (Old Town)", "Presqu'ile", "Croix-Rousse", "Brotteaux & Part-Dieu", "Guillotiere"]},
            "Marseille": {"lat": 43.2965, "lon": 5.3698, "localities": ["Vieux-Port", "Le Panier", "Cours Julien", "La Corniche", "Prado"]},
            "Nice": {"lat": 43.7102, "lon": 7.2620, "localities": ["Vieux Nice", "Promenade des Anglais", "Carre d'Or", "Port Lympia", "Liberation"]},
            "Bordeaux": {"lat": 44.8378, "lon": -0.5792, "localities": ["Chartrons", "Saint-Pierre", "Triangle d'Or", "Saint-Michel", "Victoire"]},
            "Toulouse": {"lat": 43.6047, "lon": 1.4442, "localities": ["Capitole", "Carmes", "Saint-Cyprien", "Compans-Caffarelli"]}
        }
    },
    "Germany": {
        "code": 49, "currency": "Dollar($)",
        "cities": {
            "Berlin": {"lat": 52.5200, "lon": 13.4050, "localities": ["Mitte", "Kreuzberg", "Friedrichshain", "Prenzlauer Berg", "Neukolln", "Charlottenburg", "Schoneberg", "Moabit"]},
            "Munich": {"lat": 48.1351, "lon": 11.5820, "localities": ["Altstadt", "Schwabing", "Glockenbachviertel", "Maxvorstadt", "Haidhausen", "Au"]},
            "Frankfurt": {"lat": 50.1109, "lon": 8.6821, "localities": ["Innenstadt & Altstadt", "Sachsenhausen", "Westend", "Nordend", "Bornheim", "Bahnhofsviertel"]},
            "Hamburg": {"lat": 53.5511, "lon": 9.9937, "localities": ["Sternschanze (Schanzenviertel)", "Altona & Ottensen", "HafenCity", "St. Pauli", "St. Georg", "Eppendorf"]},
            "Cologne": {"lat": 50.9375, "lon": 6.9603, "localities": ["Altstadt", "Belgisches Viertel", "Ehrenfeld", "Sudstadt"]},
            "Stuttgart": {"lat": 48.7758, "lon": 9.1829, "localities": ["Stuttgart-Mitte", "Stuttgart-Sud", "Stuttgart-West", "Bad Cannstatt"]}
        }
    },
    "Greece": {
        "code": 30, "currency": "Dollar($)",
        "cities": {
            "Athens": {"lat": 37.9838, "lon": 23.7275, "localities": ["Plaka & Monastiraki", "Koukaki", "Kolonaki", "Psyrri", "Exarcheia", "Glyfada", "Kifisia", "Piraeus"]},
            "Thessaloniki": {"lat": 40.6401, "lon": 22.9444, "localities": ["Ladadika", "Aristotelous Square", "Ano Poli", "Kalamaria"]},
            "Heraklion (Crete)": {"lat": 35.3387, "lon": 25.1442, "localities": ["Lions Square", "Old Venetian Harbour", "Agios Titos"]}
        }
    },
    "India": {
        "code": 1, "currency": "Indian Rupees(Rs.)",
        "cities": {
            "New Delhi": {"lat": 28.6139, "lon": 77.2090, "localities": ["Connaught Place", "Hauz Khas Village", "Greater Kailash 1 & 2", "Khan Market", "Defence Colony", "Chandni Chowk", "Rajouri Garden", "Saket", "Karol Bagh", "Pitampura", "Vasant Kunj", "South Extension", "Dwarka", "Janpath", "Lajpat Nagar"]},
            "Mumbai": {"lat": 19.0760, "lon": 72.8777, "localities": ["Bandra West (Pali Hill & Carter Rd)", "Colaba", "Juhu", "Lower Parel & Kamala Mills", "Andheri West (Lokhandwala)", "Powai", "Kala Ghoda & Fort", "Marine Drive & Nariman Point", "Worli", "Dadar", "Goregaon", "Malad", "Borivali"]},
            "Bangalore": {"lat": 12.9716, "lon": 77.5946, "localities": ["Indiranagar (100ft & 12th Main)", "Koramangala (Blocks 4, 5, 6)", "MG Road & Church Street", "Lavelle Road", "Whitefield", "HSR Layout", "JP Nagar", "Jayanagar", "Bellandur", "Malleshwaram", "Sadashivanagar", "Electronic City"]},
            "Hyderabad": {"lat": 17.3850, "lon": 78.4867, "localities": ["Jubilee Hills (Road 36 & 45)", "Banjara Hills (Road 1 & 12)", "Gachibowli", "Hitec City & Madhapur", "Kondapur", "Begumpet", "Secunderabad", "Charminar & Old City", "Himayath Nagar", "Kukatpally"]},
            "Chennai": {"lat": 13.0827, "lon": 80.2707, "localities": ["Nungambakkam (Khader Nawaz Khan Rd)", "T. Nagar", "Adyar", "Besant Nagar (Elliot's Beach)", "Alwarpet", "Anna Nagar", "Mylapore", "Velachery", "OMR (Thoraipakkam & Perungudi)", "RA Puram"]},
            "Kolkata": {"lat": 22.5726, "lon": 88.3639, "localities": ["Park Street", "Ballygunge", "Salt Lake (Sector 1 & 5)", "New Town", "Southern Avenue", "Gariahat", "Camac Street", "Alipore", "Esplanade & Dharmatala", "Behala"]},
            "Pune": {"lat": 18.5204, "lon": 73.8567, "localities": ["Koregaon Park (North Main Rd)", "Kalyani Nagar", "Viman Nagar", "FC Road & JM Road", "Baner & Balewadi High Street", "Aundh", "Kothrud", "Wakad", "Hinjawadi", "Magarpatta & Hadapsar"]},
            "Gurgaon": {"lat": 28.4595, "lon": 77.0266, "localities": ["Cyber Hub (DLF Phase 2)", "Sector 29 (Market Hub)", "Golf Course Road", "Sector 56 & 57", "Sohna Road", "DLF Phase 4 (Galleria Market)", "Ambience Mall", "MG Road"]},
            "Noida": {"lat": 28.5355, "lon": 77.3910, "localities": ["Sector 18 (Atta Market)", "Sector 62", "Sector 50", "Sector 104 (Boutique Hub)", "Sector 137", "Sector 76", "Greater Noida (Pari Chowk)"]},
            "Ahmedabad": {"lat": 23.0225, "lon": 72.5714, "localities": ["SG Highway", "Bodakdev & Sindhu Bhavan Rd", "Prahlad Nagar", "Vastrapur", "Navrangpura", "Maninagar", "C.G. Road", "Satellite"]},
            "Jaipur": {"lat": 26.9124, "lon": 75.7873, "localities": ["C Scheme", "Malviya Nagar", "Vaishali Nagar", "Raja Park", "MI Road", "Bapu Bazaar", "Mansarovar"]},
            "Chandigarh": {"lat": 30.7333, "lon": 76.7794, "localities": ["Sector 26 (Madhya Marg)", "Sector 35", "Sector 8 & 9 (Inner Markets)", "Sector 17 (Plaza)", "Sector 7", "Mohali Phase 7", "Panchkula Sector 9"]},
            "Kochi": {"lat": 9.9312, "lon": 76.2673, "localities": ["Fort Kochi (Princess Street)", "Panampilly Nagar", "Marine Drive", "Edappally (Lulu Mall)", "Kakkanad (Infopark)", "MG Road", "Kaloor"]},
            "Goa": {"lat": 15.2993, "lon": 74.1240, "localities": ["Anjuna & Vagator", "Panaji (Fontainhas)", "Calangute & Baga", "Candolim", "Assagao", "Morjim & Ashwem", "Margao", "Colva & Benaulim"]},
            "Lucknow": {"lat": 26.8467, "lon": 80.9462, "localities": ["Hazratganj", "Gomti Nagar (Vibhuti Khand)", "Aliganj", "Aminabad (Chowk)", "Indira Nagar", "Mahanagar"]},
            "Indore": {"lat": 22.7196, "lon": 75.8577, "localities": ["Vijay Nagar", "Chappan Dukan", "Sarafa Bazaar", "Palasia", "Bhawarkuan", "Annapurna"]},
            "Coimbatore": {"lat": 11.0168, "lon": 76.9558, "localities": ["RS Puram", "Gandhipuram", "Race Course", "Peelamedu", "Saibaba Colony"]},
            "Surat": {"lat": 21.1702, "lon": 72.8311, "localities": ["Piplod", "Adajan", "Ghod Dod Road", "Vesu", "Varachha"]},
            "Vadodara": {"lat": 22.3072, "lon": 73.1812, "localities": ["Alkapuri", "Old Padra Road", "Fatehgunj", "Vasna", "Gotri"]},
            "Bhopal": {"lat": 23.2599, "lon": 77.4126, "localities": ["Arera Colony", "MP Nagar (Zone 1 & 2)", "New Market", "Kolar Road", "Shahpura"]},
            "Patna": {"lat": 25.5941, "lon": 85.1376, "localities": ["Frazer Road", "Boring Road", "Kankarbagh", "Bailey Road", "Patliputra Colony"]},
            "Bhubaneshwar": {"lat": 20.2961, "lon": 85.8245, "localities": ["Saheed Nagar", "Jayadev Vihar", "Patia (KIIT Rd)", "Chandrasekharpur", "Khandagiri"]},
            "Visakhapatnam": {"lat": 17.6868, "lon": 83.2185, "localities": ["Siripuram", "Beach Road", "MVP Colony", "Dwaraka Nagar", "Gajuwaka"]},
            "Amritsar": {"lat": 31.6340, "lon": 74.8723, "localities": ["Ranjit Avenue", "Lawrence Road", "Town Hall & Golden Temple Area", "Mall Road", "Heritage Street"]},
            "Varanasi": {"lat": 25.3176, "lon": 82.9739, "localities": ["Assi Ghat", "Dashashwamedh", "Cantonment (Nadesar)", "Lanka & BHU", "Sigra"]},
            "Dehradun": {"lat": 30.3165, "lon": 78.0322, "localities": ["Rajpur Road", "Chakrata Road", "Paltan Bazaar", "Ballupur", "Jakhan"]},
            "Agra": {"lat": 27.1767, "lon": 78.0081, "localities": ["Tajganj", "Fatehabad Road", "Sadar Bazaar", "Civil Lines", "Sanjay Place"]},
            "Ludhiana": {"lat": 30.9010, "lon": 75.8573, "localities": ["Sarabha Nagar", "Model Town", "Ferozepur Road", "Civil Lines", "Pakhowal Road"]},
            "Guwahati": {"lat": 26.1445, "lon": 91.7362, "localities": ["GS Road (Christian Basti)", "Uzan Bazaar", "Pan Bazaar", "Zoo Road", "Six Mile", "Beltola"]},
            "Ranchi": {"lat": 23.3441, "lon": 85.3096, "localities": ["Main Road", "Lalpur", "Doranda", "Harmu", "Ashok Nagar", "Bariatu"]},
            "Puducherry": {"lat": 11.9416, "lon": 79.8083, "localities": ["White Town (French Quarter)", "Heritage Town", "Auroville Main Rd", "Mission Street", "Beach Road"]}
        }
    },
    "Indonesia": {
        "code": 94, "currency": "Indonesian Rupiah(IDR)",
        "cities": {
            "Jakarta": {"lat": -6.2088, "lon": 106.8456, "localities": ["Senopati & Gunawarman", "Mega Kuningan", "SCBD (Sudirman)", "PIK (Pantai Indah Kapuk)", "Kelapa Gading", "Menteng", "Kemang", "Pluit", "Pondok Indah"]},
            "Bali": {"lat": -8.4095, "lon": 115.1889, "localities": ["Seminyak & Petitenget", "Canggu (Batu Bolong & Berawa)", "Ubud", "Uluwatu", "Sanur", "Kuta", "Jimbaran", "Nusa Dua"]},
            "Bandung": {"lat": -6.9175, "lon": 107.6191, "localities": ["Dago", "Riau (LLRE Martadinata)", "Braga", "Cihampelas", "Setiabudi"]},
            "Surabaya": {"lat": -7.2575, "lon": 112.7521, "localities": ["Tunjungan", "Darmo", "Gubeng", "Kertajaya", "Pakuwon"]}
        }
    },
    "Ireland": {
        "code": 353, "currency": "Dollar($)",
        "cities": {
            "Dublin": {"lat": 53.3498, "lon": -6.2603, "localities": ["Temple Bar", "Grafton Street & Creative Quarter", "Camden Street & Portobello", "Ranelagh", "Docklands", "Stoneybatter", "Rathmines"]},
            "Cork": {"lat": 51.8985, "lon": -8.4756, "localities": ["Victorian Quarter", "Oliver Plunkett St", "French Church St"]},
            "Galway": {"lat": 53.2707, "lon": -9.0568, "localities": ["Latin Quarter", "Salthill", "Eyre Square"]}
        }
    },
    "Israel": {
        "code": 972, "currency": "Dollar($)",
        "cities": {
            "Tel Aviv": {"lat": 32.0853, "lon": 34.7818, "localities": ["Florentin", "Neve Tzedek", "Rothschild Boulevard", "Dizengoff Street", "Jaffa (Old Port)", "Carmel Market Area", "Sarona"]},
            "Jerusalem": {"lat": 31.7683, "lon": 35.2137, "localities": ["Mahane Yehuda Market", "German Colony (Emek Refaim)", "Jaffa Street", "Old City"]}
        }
    },
    "Italy": {
        "code": 39, "currency": "Dollar($)",
        "cities": {
            "Rome": {"lat": 41.9028, "lon": 12.4964, "localities": ["Trastevere", "Monti", "Centro Storico & Campo de' Fiori", "Testaccio", "Prati", "Piazza Navona", "San Lorenzo", "Parioli"]},
            "Milan": {"lat": 45.4642, "lon": 9.1900, "localities": ["Brera", "Navigli & Porta Ticinese", "Porta Nuova & Isola", "Duomo & Galleria", "Porta Romana", "Tortona", "Corso Como"]},
            "Florence": {"lat": 43.7696, "lon": 11.2558, "localities": ["Oltrarno (Santo Spirito)", "Santa Croce", "San Lorenzo & Mercato Centrale", "Duomo & Tornabuoni", "San Frediano"]},
            "Naples": {"lat": 40.8518, "lon": 14.2681, "localities": ["Spaccanapoli & Centro Storico", "Chiaia", "Vomero", "Lungomare & Mergellina", "Sanita"]},
            "Venice": {"lat": 45.4408, "lon": 12.3155, "localities": ["Cannaregio", "San Marco", "Dorsoduro", "San Polo", "Castello", "Santa Croce"]}
        }
    },
    "Japan": {
        "code": 81, "currency": "Dollar($)",
        "cities": {
            "Tokyo": {"lat": 35.6762, "lon": 139.6503, "localities": ["Shibuya & Oku-Shibuya", "Shinjuku & Omoide Yokocho", "Ginza", "Roppongi & Azabu-Juban", "Asakusa & Ueno", "Ebisu & Daikanyama", "Shimokitazawa", "Akihabara", "Ikebukuro", "Tsukiji"]},
            "Osaka": {"lat": 34.6937, "lon": 135.5023, "localities": ["Dotonbori & Namba", "Umeda & Kita", "Shinsaibashi & Americamura", "Shinsekai", "Tennoji", "Fukushima", "Kitahama"]},
            "Kyoto": {"lat": 35.0116, "lon": 135.7681, "localities": ["Gion & Higashiyama", "Pontocho Alley", "Kawaramachi", "Arashiyama", "Nishiki Market Area", "Kyoto Station Area"]},
            "Fukuoka": {"lat": 33.5904, "lon": 130.4017, "localities": ["Tenjin", "Hakata & Yatai Stalls", "Nakasu", "Daimyo", "Yakuin"]},
            "Sapporo": {"lat": 43.0618, "lon": 141.3545, "localities": ["Susukino (Ramen Yokocho)", "Odori", "Tanukikoji", "Maruyama"]}
        }
    },
    "Jordan": {
        "code": 962, "currency": "Dollar($)",
        "cities": {
            "Amman": {"lat": 31.9454, "lon": 35.9284, "localities": ["Rainbow Street (Jabal Amman)", "Abdali Boulevard", "Weibdeh", "Sweifieh", "Abdoun", "Downtown (Al-Balad)"]}
        }
    },
    "Kenya": {
        "code": 254, "currency": "Dollar($)",
        "cities": {
            "Nairobi": {"lat": -1.2921, "lon": 36.8219, "localities": ["Westlands", "Karen", "Kilimani", "Lavington", "Gigiri (UN Quarter)", "CBD", "Upper Hill", "Parklands"]},
            "Mombasa": {"lat": -4.0435, "lon": 39.6682, "localities": ["Nyali", "Old Town", "Bamburi", "Diani Beach Area"]}
        }
    },
    "Kuwait": {
        "code": 965, "currency": "Dollar($)",
        "cities": {
            "Kuwait City": {"lat": 29.3759, "lon": 47.9774, "localities": ["Salmiya", "Sharq & Kuwait Towers", "Shuwaikh Industrial Area (Cafes)", "Bneid Al-Gar", "Al Kout", "The Avenues Area"]}
        }
    },
    "Malaysia": {
        "code": 60, "currency": "Dollar($)",
        "cities": {
            "Kuala Lumpur": {"lat": 3.1390, "lon": 101.6869, "localities": ["Bukit Bintang & Changkat", "Bangsar", "Chinatown (Petaling St)", "KLCC & Jalan P. Ramlee", "Mont Kiara", "Damansara Heights", "Brickfields (Little India)", "TTDI", "Subang Jaya"]},
            "Penang (George Town)": {"lat": 5.4164, "lon": 100.3327, "localities": ["Chulia Street & Heritage Core", "Gurney Drive", "Lebuh Kimberley (Hawker)", "Batu Ferringhi", "Tanjung Tokong"]},
            "Johor Bahru": {"lat": 1.4927, "lon": 103.7414, "localities": ["Jalan Dhoby (Heritage)", "Mount Austin", "Permas Jaya", "Danga Bay"]}
        }
    },
    "Mexico": {
        "code": 52, "currency": "Dollar($)",
        "cities": {
            "Mexico City (CDMX)": {"lat": 19.4326, "lon": -99.1332, "localities": ["Roma Norte & Sur", "Condesa", "Polanco", "Juarez & Zona Rosa", "Coyoacan", "Centro Historico", "San Angel", "Santa Fe", "Cuauhtemoc"]},
            "Guadalajara": {"lat": 20.6597, "lon": -103.3496, "localities": ["Colonia Americana", "Chapultepec", "Providencia", "Tlaquepaque", "Zapopan Centro"]},
            "Monterrey": {"lat": 25.6866, "lon": -100.3161, "localities": ["San Pedro Garza Garcia", "Barrio Antiguo", "Valle Oriente", "Centro"]},
            "Cancun / Riviera Maya": {"lat": 21.1619, "lon": -86.8515, "localities": ["Hotel Zone (Zona Hotelera)", "Downtown (El Centro)", "Playa del Carmen (5th Ave)", "Tulum Town & Beach"]}
        }
    },
    "Morocco": {
        "code": 212, "currency": "Dollar($)",
        "cities": {
            "Casablanca": {"lat": 33.5731, "lon": -7.5898, "localities": ["Gauthier", "Maarif", "Ain Diab (Corniche)", "Anfa", "Old Medina", "Habous"]},
            "Marrakech": {"lat": 31.6295, "lon": -7.9811, "localities": ["Jemaa el-Fnaa & Medina", "Gueliz", "Hivernage", "Palmeraie", "Kasbah"]},
            "Rabat": {"lat": 34.020882, "lon": -6.84165, "localities": ["Agdal", "Hassan", "Kasbah of the Udayas", "Souissi"]}
        }
    },
    "Netherlands": {
        "code": 31, "currency": "Dollar($)",
        "cities": {
            "Amsterdam": {"lat": 52.3676, "lon": 4.9041, "localities": ["De Pijp", "Jordaan", "Grachtengordel (Canal Belt)", "Amsterdam-Oost (East)", "Oud-West", "Centrum & Red Light", "Westerpark", "Noord"]},
            "Rotterdam": {"lat": 51.9244, "lon": 4.4777, "localities": ["Witte de Withstraat", "Kop van Zuid", "Markthal Area", "Delfshaven", "Oude Haven"]},
            "The Hague": {"lat": 52.0705, "lon": 4.3007, "localities": ["Binnenhof & Centrum", "Scheveningen Beach", "Zeeheldenkwartier", "Archipelbuurt"]},
            "Utrecht": {"lat": 52.0907, "lon": 5.1214, "localities": ["Oudegracht", "Wittevrouwen", "Binnenstad", "Lombok"]}
        }
    },
    "New Zealand": {
        "code": 148, "currency": "NewZealand($)",
        "cities": {
            "Auckland": {"lat": -36.8485, "lon": 174.7633, "localities": ["Ponsonby", "Britomart & Viaduct Harbour", "Wynyard Quarter", "K' Road (Karangahape)", "CBD", "Parnell", "Takapuna", "Newmarket", "Mission Bay"]},
            "Wellington City": {"lat": -41.2865, "lon": 174.7762, "localities": ["Cuba Street", "Courtenay Place", "Te Aro", "Waterfront & Lambton Quay", "Newtown", "Mount Victoria"]},
            "Christchurch": {"lat": -43.5321, "lon": 172.6362, "localities": ["CBD The Terrace", "Victoria Street", "Merivale", "Addington"]},
            "Queenstown": {"lat": -45.0312, "lon": 168.6626, "localities": ["Mall & Waterfront", "Shotover Street", "Frankton"]}
        }
    },
    "Nigeria": {
        "code": 234, "currency": "Dollar($)",
        "cities": {
            "Lagos": {"lat": 6.5244, "lon": 3.3792, "localities": ["Victoria Island (VI)", "Lekki Phase 1", "Ikoyi", "Ikeja GRA", "Surulere", "Marina & Lagos Island", "Yaba", "Banana Island"]},
            "Abuja": {"lat": 9.0765, "lon": 7.3986, "localities": ["Maitama", "Wuse 2", "Garki", "Asokoro", "Jabi", "Central Business District"]}
        }
    },
    "Norway": {
        "code": 47, "currency": "Dollar($)",
        "cities": {
            "Oslo": {"lat": 59.9139, "lon": 10.7522, "localities": ["Grünerløkka", "Aker Brygge & Tjuvholmen", "Sentrum & Karl Johan", "Majorstuen", "Frogner", "Vulkan & Mathallen", "Gamle Oslo"]},
            "Bergen": {"lat": 60.3913, "lon": 5.3221, "localities": ["Bryggen & Vågen", "Sentrum", "Nordnes", "Sandviken"]}
        }
    },
    "Oman": {
        "code": 968, "currency": "Dollar($)",
        "cities": {
            "Muscat": {"lat": 23.5880, "lon": 58.3829, "localities": ["Al Mouj (The Wave)", "Madinat Al Sultan Qaboos (MQ)", "Al Qurum", "Muttrah Corniche", "Al Khuwair", "Azaiba"]}
        }
    },
    "Pakistan": {
        "code": 92, "currency": "Dollar($)",
        "cities": {
            "Karachi": {"lat": 24.8607, "lon": 67.0011, "localities": ["Clifton & Do Darya", "DHA (Defence Phases 5 & 6)", "Burns Road (Food St)", "Gulshan-e-Iqbal", "Saddar", "PECHS & Tariq Road", "North Nazimabad", "Bahria Town"]},
            "Lahore": {"lat": 31.5204, "lon": 74.3587, "localities": ["Gulberg (MM Alam Road)", "DHA (Phases 3, 5, 6)", "Old City & Gawalmandi Food Street", "Model Town", "Johar Town", "Mall Road", "Cantt"]},
            "Islamabad": {"lat": 33.6844, "lon": 73.0479, "localities": ["Sector F-6 (Super Market)", "Sector F-7 (Jinnah Super)", "Sector F-10 & F-11", "Beverly Centre & Blue Area", "Kohsar Market", "Centaurus Area", "Bahria Town"]}
        }
    },
    "Philippines": {
        "code": 162, "currency": "Botswana Pula(P)",
        "cities": {
            "Makati City": {"lat": 14.5547, "lon": 121.0244, "localities": ["Poblacion (Heritage & Hipster)", "Ayala Center & Glorietta", "Legazpi Village", "Salcedo Village", "Rockwell Center", "Bel-Air", "San Lorenzo"]},
            "Taguig City (BGC)": {"lat": 14.5176, "lon": 121.0509, "localities": ["Bonifacio High Street", "Uptown Bonifacio", "Forbes Town Center", "Burgos Circle", "Serendra", "McKinley Hill"]},
            "Quezon City": {"lat": 14.6760, "lon": 121.0437, "localities": ["Tomas Morato & Timog", "Maginhawa Food District", "Cubao Expo", "East Avenue", "Banawe (Chinatown North)", "Katipunan"]},
            "Pasig City": {"lat": 14.5764, "lon": 121.0851, "localities": ["Kapitolyo (Gourmet Street)", "Ortigas Center", "Tiendesitas", "Ugong"]},
            "Manila City": {"lat": 14.5995, "lon": 120.9842, "localities": ["Binondo (Oldest Chinatown)", "Malate & Ermita", "Intramuros", "Roxas Boulevard"]},
            "Mandaluyong City": {"lat": 14.5794, "lon": 121.0359, "localities": ["SM Megamall Area", "Greenfield District", "Highway Hills"]},
            "Pasay City": {"lat": 14.5378, "lon": 120.9993, "localities": ["Mall of Asia Complex", "Newport City / Resorts World", "Baclaran"]},
            "San Juan City": {"lat": 14.6019, "lon": 121.0355, "localities": ["Greenhills Shopping Center", "Little Baguio", "Wilson Street"]}
        }
    },
    "Poland": {
        "code": 48, "currency": "Dollar($)",
        "cities": {
            "Warsaw": {"lat": 52.2297, "lon": 21.0122, "localities": ["Srodmiescie (Downtown)", "Nowy Swiat & Chmielna", "Praga-Polnoc (Koneser)", "Mokotow", "Powisle", "Zoliborz", "Old Town"]},
            "Krakow": {"lat": 50.0647, "lon": 19.9450, "localities": ["Kazimierz (Jewish Quarter)", "Stare Miasto (Main Square)", "Podgorze", "Kleparz"]},
            "Wroclaw": {"lat": 51.1079, "lon": 17.0385, "localities": ["Rynek (Market Square)", "Nadodrze", "Ostrow Tumski"]}
        }
    },
    "Portugal": {
        "code": 351, "currency": "Dollar($)",
        "cities": {
            "Lisbon": {"lat": 38.7223, "lon": -9.1393, "localities": ["Chiado & Bairro Alto", "Alfama & Graca", "Principe Real", "Baixa Pombalina", "Cais do Sodre & Time Out Market", "Belem", "Campo de Ourique", "Parque das Nacoes"]},
            "Porto": {"lat": 41.1579, "lon": -8.6291, "localities": ["Ribeira Waterfront", "Baixa & Cedofeita", "Foz do Douro", "Miragaia", "Boavista"]},
            "Faro (Algarve)": {"lat": 37.0194, "lon": -7.9304, "localities": ["Old Town (Cidade Velha)", "Marina", "Albufeira Strip Area"]}
        }
    },
    "Qatar": {
        "code": 166, "currency": "Qatari Rial(QR)",
        "cities": {
            "Doha": {"lat": 25.2854, "lon": 51.5310, "localities": ["Souq Waqif", "The Pearl-Qatar (Porto Arabia & Qanat Quartier)", "West Bay & Diplomatic Area", "Katara Cultural Village", "Msheireb Downtown", "Lusail Marina", "Al Sadd", "Old Airport"]}
        }
    },
    "Romania": {
        "code": 40, "currency": "Dollar($)",
        "cities": {
            "Bucharest": {"lat": 44.4268, "lon": 26.1025, "localities": ["Centrul Vechi (Old Town)", "Floreasca", "Dorobanti", "Herastrau Park & Aviatorilor", "Cotroceni", "Unirii Square"]},
            "Cluj-Napoca": {"lat": 46.7712, "lon": 23.6236, "localities": ["Unirii Square & Old Town", "Muzeului Square", "Gheorgheni"]}
        }
    },
    "Russia": {
        "code": 7, "currency": "Dollar($)",
        "cities": {
            "Moscow": {"lat": 55.7558, "lon": 37.6173, "localities": ["Patriarshiye Prundi (Patriarch's Ponds)", "Arbat", "Kitay-Gorod", "Tverskaya", "Zamoskvorechye", "White Square (Belorusskaya)", "Krasny Oktyabr", "Danilovsky Market Area"]},
            "Saint Petersburg": {"lat": 59.9343, "lon": 30.3351, "localities": ["Rubinshteyna Street", "Nevsky Prospect", "Petrogradskaya Side", "Vasilyevsky Island", "Fontanka Embankment", "New Holland Island"]}
        }
    },
    "Saudi Arabia": {
        "code": 966, "currency": "Dollar($)",
        "cities": {
            "Riyadh": {"lat": 24.7136, "lon": 46.6753, "localities": ["Al Olaya & Tahlia Street", "Hittin & Riyadh Boulevard", "Al Malqa", "Diplomatic Quarter (DQ)", "Al Nakheel", "As Sulimaniyah", "KAFD (Financial District)"]},
            "Jeddah": {"lat": 21.4858, "lon": 39.1925, "localities": ["Al Corniche Waterfront", "Al Rawdah", "Al Hamra", "Al Zahra", "Al Balad (Old Historic)", "Al Murjan", "Obhur"]},
            "Dammam / Khobar": {"lat": 26.2172, "lon": 50.1971, "localities": ["Al Khobar Corniche", "Al Olaya Khobar", "Dammam Downtown"]}
        }
    },
    "Singapore": {
        "code": 184, "currency": "Dollar($)",
        "cities": {
            "Singapore": {"lat": 1.3521, "lon": 103.8198, "localities": ["Marina Bay & Sands", "Orchard Road & Tanglin", "Chinatown & Keong Saik Road", "Tanjong Pagar & Telok Ayer", "Clarke Quay & Robertson Quay", "Tiong Bahru", "Bugis & Kampong Glam (Arab St)", "Dempsey Hill", "Little India", "Katong & East Coast (Joo Chiat)", "Holland Village", "Sentosa Cove", "Novena", "Jurong East"]}
        }
    },
    "South Africa": {
        "code": 189, "currency": "Rand(R)",
        "cities": {
            "Cape Town": {"lat": -33.9249, "lon": 18.4241, "localities": ["V&A Waterfront", "Bree Street & Kloof Street (City Bowl)", "Camps Bay Promenade", "Sea Point", "Green Point", "Constantia (Winelands)", "Woodstock", "Kalk Bay", "Gardens"]},
            "Johannesburg": {"lat": -26.2041, "lon": 28.0473, "localities": ["Rosebank", "Sandton & Nelson Mandela Square", "Parkhurst (4th Avenue)", "Melville", "Maboneng Precinct", "Illovo", "Greenside", "Hyde Park", "Fourways"]},
            "Pretoria": {"lat": -25.7479, "lon": 28.2293, "localities": ["Menlyn & Time Square", "Hazelwood (The Village)", "Brooklyn", "Hatfield", "Waterkloof"]},
            "Durban": {"lat": -29.8587, "lon": 31.0218, "localities": ["Florida Road (Morningside)", "Umhlanga Rocks & Village", "Durban Beachfront (Golden Mile)", "Glenwood"]}
        }
    },
    "South Korea": {
        "code": 82, "currency": "Dollar($)",
        "cities": {
            "Seoul": {"lat": 37.5665, "lon": 126.9780, "localities": ["Gangnam & Apgujeong (Rodeo)", "Hongdae & Yeonnam-dong", "Itaewon & Hannam-dong", "Myeongdong", "Insadong & Ikseon-dong", "Seongsu-dong (Cafes)", "Sinchon", "Jongno & Gwangjang Market", "Yeouido"]},
            "Busan": {"lat": 35.1796, "lon": 129.0756, "localities": ["Haeundae Beach", "Gwangalli Beach & Millak", "Seomyeon", "Nampo-dong & Jagalchi", "Centum City"]},
            "Jeju Island": {"lat": 33.4996, "lon": 126.5312, "localities": ["Jeju City Center", "Seogwipo", "Aewol Coastal Road", "Jungmun Tourist Complex"]}
        }
    },
    "Spain": {
        "code": 34, "currency": "Dollar($)",
        "cities": {
            "Madrid": {"lat": 40.4168, "lon": -3.7038, "localities": ["Malasana & Chueca", "La Latina & Cava Baja", "Barrio de Salamanca", "Centro (Puerta del Sol & Gran Via)", "Chamberi", "Retiro & Ibiza", "Lavapies", "Huertas (Barrio de las Letras)"]},
            "Barcelona": {"lat": 41.3879, "lon": 2.1699, "localities": ["El Born & Gothic Quarter (Barri Gotic)", "Eixample (Left & Right)", "Gracia", "Barceloneta Beach", "Poble-Sec", "Poblenou", "Raval", "Sarria-Sant Gervasi"]},
            "Seville": {"lat": 37.3891, "lon": -5.9845, "localities": ["Santa Cruz", "Triana", "Alameda de Hercules", "El Arenal", "Centro"]},
            "Valencia": {"lat": 39.4699, "lon": -0.3763, "localities": ["El Carmen", "Russafa (Ruzafa)", "Ciutat Vella", "Canovas", "El Cabanyal Beach"]},
            "San Sebastian / Donostia": {"lat": 43.3183, "lon": -1.9812, "localities": ["Parte Vieja (Old Town Pintxos)", "Gros", "Centro & La Concha"]},
            "Bilbao": {"lat": 43.2630, "lon": -2.9350, "localities": ["Casco Viejo (Seven Streets)", "Abando", "Indautxu"]}
        }
    },
    "Sri Lanka": {
        "code": 191, "currency": "Sri Lankan Rupee(LKR)",
        "cities": {
            "Colombo": {"lat": 6.9271, "lon": 79.8612, "localities": ["Kollupitiya (Colombo 3)", "Bambalapitiya (Colombo 4)", "Cinnamon Gardens (Colombo 7)", "Fort & Galle Face Green", "Mount Lavinia", "Pettah", "Havelock Town", "Rajagiriya", "Dehiwala"]},
            "Kandy": {"lat": 7.2906, "lon": 80.6337, "localities": ["City Centre & Lake Round", "Peradeniya", "Katugastota"]},
            "Galle": {"lat": 6.0535, "lon": 80.2210, "localities": ["Galle Fort Heritage", "Unawatuna Beach Area", "Hikkaduwa Area"]}
        }
    },
    "Sweden": {
        "code": 46, "currency": "Dollar($)",
        "cities": {
            "Stockholm": {"lat": 59.3293, "lon": 18.0686, "localities": ["Sodermalm & SoFo", "Ostermalm", "Gamla Stan (Old Town)", "Vasastan", "Norrmalm & City Centre", "Kungsholmen", "Djurgarden"]},
            "Gothenburg": {"lat": 57.7089, "lon": 11.9746, "localities": ["Haga", "Linne", "Avenyn (Kungsportsavenyen)", "Majorna"]},
            "Malmo": {"lat": 55.6050, "lon": 13.0038, "localities": ["Molleplatsen & Gamla Staden", "Vastra Hamnen", "Davidshall"]}
        }
    },
    "Switzerland": {
        "code": 41, "currency": "Dollar($)",
        "cities": {
            "Zurich": {"lat": 47.3769, "lon": 8.5417, "localities": ["Altstadt (Niederdorf & Lindenhof)", "Zurich West (Industriequartier)", "Enge & Lake Promenade", "Wiedikon", "Aussersihl (Langstrasse)", "Seefeld"]},
            "Geneva": {"lat": 46.2044, "lon": 6.1432, "localities": ["Vieille Ville (Old Town)", "Eaux-Vives", "Plainpalais", "Paquis", "Carouge"]},
            "Basel": {"lat": 47.5596, "lon": 7.5886, "localities": ["Grossbasel (Old Town)", "Kleinbasel", "St. Alban"]},
            "Lucerne": {"lat": 47.0502, "lon": 8.3093, "localities": ["Altstadt & Chapel Bridge", "Neustadt", "Bruchviertel"]}
        }
    },
    "Thailand": {
        "code": 66, "currency": "Dollar($)",
        "cities": {
            "Bangkok": {"lat": 13.7563, "lon": 100.5018, "localities": ["Sukhumvit (Thong Lo & Ekkamai)", "Siam & Chidlom", "Silom & Sathorn", "Chinatown (Yaowarat)", "Ari", "Charoen Krung & Creative District", "Khao San Road Area", "Phrom Phong & Asok", "Pratunam"]},
            "Chiang Mai": {"lat": 18.7883, "lon": 98.9853, "localities": ["Old City (Ratchadamnoen)", "Nimman (Nimmanhaemin Rd)", "Night Bazaar Area", "Santitham", "Riverside (Ping River)"]},
            "Phuket": {"lat": 7.8804, "lon": 98.3923, "localities": ["Phuket Old Town (Thalang Rd)", "Patong Beach", "Kata & Karon", "Bang Tao & Laguna", "Rawai Beach"]},
            "Pattaya": {"lat": 12.9236, "lon": 100.8825, "localities": ["Walking Street & Beach Rd", "Jomtien Beach", "Naklua"]}
        }
    },
    "Turkey": {
        "code": 208, "currency": "Turkish Lira(TL)",
        "cities": {
            "Istanbul": {"lat": 41.0082, "lon": 28.9784, "localities": ["Kadikoy & Moda (Asian Side)", "Beyoglu, Taksim & Istiklal", "Karakoy & Galata", "Besiktas & Ortakoy", "Sultanahmet (Historic Peninsula)", "Nisantasi & Tesvikiye", "Bebek & Bosphorus Coast", "Cihangir", "Uskudar", "Bakirkoy"]},
            "Ankara": {"lat": 39.9334, "lon": 32.8597, "localities": ["Cankaya & Tunali Hilmi", "Kizilay", "Bahcelievler (7. Cadde)", "Gaziosmanpasa (GOP)", "Ulus & Castle Area", "Bilkent"]},
            "Izmir": {"lat": 38.4237, "lon": 27.1428, "localities": ["Alsancak & Kordon", "Karsiyaka & Bostanli", "Alacati & Cesme (Coast)", "Konak & Kemeralti", "Bornova"]},
            "Antalya": {"lat": 36.8969, "lon": 30.7133, "localities": ["Kaleiçi (Old Town)", "Lara Beach Area", "Konyaalti Beach Area"]}
        }
    },
    "UAE": {
        "code": 214, "currency": "Emirati Diram(AED)",
        "cities": {
            "Dubai": {"lat": 25.2048, "lon": 55.2708, "localities": ["Downtown Dubai & DIFC", "Dubai Marina & JBR (The Walk)", "Palm Jumeirah & The Pointe", "Jumeirah (1, 2, 3)", "Business Bay", "Deira & Creek", "Al Barsha", "City Walk & Al Wasl", "Jumeirah Lake Towers (JLT)", "Bluewaters Island", "Dubai Hills Estate", "Al Karama"]},
            "Abu Dhabi": {"lat": 24.4539, "lon": 54.3773, "localities": ["Corniche Road", "Yas Island & Marina", "Al Maryah Island & Galleria", "Saadiyat Island", "Al Zahiyah (Tourist Club)", "Al Khalidiya", "Al Bateen", "Masdar City", "Reem Island"]},
            "Sharjah": {"lat": 25.3463, "lon": 55.4209, "localities": ["Al Majaz Waterfront", "Al Qasba", "Al Taawun", "Muwaileh (Commercial & University)", "Al Nahda Sharjah", "Rolla & Heritage Area"]},
            "Ajman": {"lat": 25.4052, "lon": 55.5136, "localities": ["Ajman Corniche", "Al Nuaimia", "Al Jurf"]},
            "Ras Al Khaimah": {"lat": 25.6741, "lon": 55.9804, "localities": ["Al Marjan Island", "Al Hamra Village", "Corniche Al Qawasim"]}
        }
    },
    "United Kingdom": {
        "code": 215, "currency": "Pounds(??)",
        "cities": {
            "London": {"lat": 51.5074, "lon": -0.1278, "localities": ["Soho & West End", "Covent Garden", "Mayfair & Park Lane", "Shoreditch & Hoxton", "Chelsea & King's Road", "Notting Hill & Portobello", "City of London (Financial Core)", "Kensington & South Kensington", "Borough & London Bridge", "Camden Town", "Fitzrovia", "Brixton & Clapham", "Marylebone", "Canary Wharf", "Islington (Upper St)"]},
            "Manchester": {"lat": 53.4808, "lon": -2.2426, "localities": ["Northern Quarter", "Spinningfields", "Ancoats", "Deansgate", "Chinatown", "Didsbury", "Chorlton", "Castlefield", "Salford Quays & MediaCityUK"]},
            "Edinburgh": {"lat": 55.9533, "lon": -3.1883, "localities": ["Old Town & Royal Mile", "New Town & George Street", "Leith & Shore", "Stockbridge", "Broughton & Bruntsfield", "Grassmarket", "West End"]},
            "Birmingham": {"lat": 52.4862, "lon": -1.8904, "localities": ["Jewellery Quarter", "Digbeth & Custard Factory", "Brindleyplace & Canal", "Colmore Business District", "Moseley", "Edgbaston", "Bullring Area"]},
            "Glasgow": {"lat": 55.8642, "lon": -4.2518, "localities": ["West End & Ashton Lane", "Merchant City", "Finnieston (Argyle St)", "City Centre & Buchanan St", "Southside (Shawlands)"]},
            "Liverpool": {"lat": 53.4084, "lon": -2.9916, "localities": ["Royal Albert Dock", "Ropewalks (Bold Street)", "Baltic Triangle", "City Centre & Cavern Quarter", "Lark Lane"]},
            "Bristol": {"lat": 51.4545, "lon": -2.5879, "localities": ["Clifton Village", "Harbourside", "Stokes Croft & Gloucester Road", "Old City", "Bedminster"]},
            "Leeds": {"lat": 53.8008, "lon": -1.5491, "localities": ["City Centre & Victoria Quarter", "Call Lane & The Calls", "Headingley", "Chapel Allerton"]},
            "Newcastle": {"lat": 54.9783, "lon": -1.6178, "localities": ["Quayside", "Grainger Town", "Jesmond (Osborne Rd)", "Ouseburn"]}
        }
    },
    "United States": {
        "code": 216, "currency": "Dollar($)",
        "cities": {
            "New York City": {"lat": 40.7128, "lon": -74.0060, "localities": ["Manhattan - SoHo & Tribeca", "Manhattan - West Village & Greenwich", "Manhattan - East Village & Lower East Side", "Manhattan - Midtown & Times Square", "Manhattan - Upper East Side", "Manhattan - Upper West Side", "Manhattan - Chelsea & Meatpacking", "Brooklyn - Williamsburg", "Brooklyn - DUMBO & Brooklyn Heights", "Brooklyn - Greenpoint", "Queens - Astoria", "Queens - Flushing (Chinatown)"]},
            "Los Angeles": {"lat": 34.0522, "lon": -118.2437, "localities": ["West Hollywood & Sunset Strip", "Santa Monica & Third Street", "Beverly Hills & Rodeo Drive", "Venice (Abbot Kinney Blvd)", "Downtown LA (Arts District)", "Silver Lake & Echo Park", "Koreatown (K-Town)", "Culver City", "Pasadena & Old Town", "Glendale", "Hollywood"]},
            "Chicago": {"lat": 41.8781, "lon": -87.6298, "localities": ["West Loop & Fulton Market", "River North & Magnificent Mile", "The Loop (Downtown)", "Wicker Park & Bucktown", "Lincoln Park", "Logan Square", "Pilsen", "Lakeview & Wrigleyville", "Chinatown", "Gold Coast"]},
            "San Francisco": {"lat": 37.7749, "lon": -122.4194, "localities": ["Mission District", "SoMa (South of Market)", "North Beach (Little Italy)", "Chinatown & Financial District", "Hayes Valley", "Marina & Cow Hollow", "Castro", "Nob Hill & Russian Hill", "Fisherman's Wharf", "Richmond District", "Sunset District"]},
            "Miami": {"lat": 25.7617, "lon": -80.1918, "localities": ["Miami Beach & South Beach (Ocean Dr)", "Brickell (Financial Hub)", "Wynwood (Arts District)", "Design District", "Downtown Miami", "Little Havana (Calle Ocho)", "Coconut Grove", "Coral Gables"]},
            "Houston": {"lat": 29.7604, "lon": -95.3698, "localities": ["Montrose", "The Heights", "Downtown & Theater District", "Galleria & Uptown", "Midtown", "Rice Village", "Chinatown (Bellaire Blvd)"]},
            "Austin": {"lat": 30.2672, "lon": -97.7431, "localities": ["Downtown & 6th Street", "South Congress (SoCo)", "East Austin", "Rainey Street Historic District", "The Domain", "Zilker & Barton Springs", "Mueller"]},
            "Seattle": {"lat": 47.6062, "lon": -122.3321, "localities": ["Capitol Hill", "Pike Place Market & Belltown", "Downtown & Waterfront", "Ballard", "Fremont", "Queen Anne", "South Lake Union", "International District"]},
            "Boston": {"lat": 42.3601, "lon": -71.0589, "localities": ["North End (Little Italy)", "Back Bay & Newbury St", "Seaport District", "Beacon Hill", "South End", "Cambridge & Harvard Square", "Fenway", "Downtown Crossing"]},
            "Washington D.C.": {"lat": 38.9072, "lon": -77.0369, "localities": ["Georgetown (M Street)", "Dupont Circle & Adams Morgan", "14th Street Corridor & Logan Circle", "Downtown & Penn Quarter", "Navy Yard & Capitol Riverfront", "Wharf DC", "Shaw & U Street", "Capitol Hill"]},
            "Atlanta": {"lat": 33.7490, "lon": -84.3880, "localities": ["Midtown & Peachtree St", "Buckhead", "Inman Park & Krog St", "Old Fourth Ward (Ponce City Market)", "Downtown", "West Midtown", "Virginia-Highland", "Decatur"]},
            "Dallas": {"lat": 32.7767, "lon": -96.7970, "localities": ["Uptown & McKinney Ave", "Deep Ellum", "Bishop Arts District", "Downtown & Arts District", "Lower Greenville", "Design District", "Knox-Henderson"]},
            "Las Vegas": {"lat": 36.1699, "lon": -115.1398, "localities": ["The Strip (Las Vegas Blvd)", "Downtown & Fremont Street", "Arts District", "Chinatown (Spring Mountain Rd)", "Summerlin", "Henderson"]},
            "Orlando": {"lat": 28.5383, "lon": -81.3792, "localities": ["International Drive (I-Drive)", "Downtown & Thornton Park", "Winter Park (Park Ave)", "Lake Nona", "Universal / CityWalk Area", "Disney Springs Area"]},
            "Denver": {"lat": 39.7392, "lon": -104.9903, "localities": ["RiNo (River North Art District)", "LoDo (Lower Downtown)", "Capitol Hill", "Cherry Creek", "Highlands (LoHi)", "Baker & South Broadway"]},
            "San Diego": {"lat": 32.7157, "lon": -117.1611, "localities": ["Gaslamp Quarter", "Little Italy", "La Jolla & Prospect St", "North Park", "Pacific Beach", "Coronado", "Ocean Beach", "Hillcrest"]},
            "Philadelphia": {"lat": 39.9526, "lon": -75.1652, "localities": ["Center City & Rittenhouse Square", "Old City", "Fishtown", "East Passyunk (South Philly)", "Northern Liberties", "University City", "Chinatown"]},
            "Phoenix": {"lat": 33.4484, "lon": -112.0740, "localities": ["Downtown Phoenix", "Scottsdale Old Town", "Roosevelt Row", "Biltmore Area", "Tempe (Mill Ave)", "Paradise Valley"]}
        }
    },
    "Vietnam": {
        "code": 84, "currency": "Dollar($)",
        "cities": {
            "Ho Chi Minh City (Saigon)": {"lat": 10.8231, "lon": 106.6297, "localities": ["District 1 (Dong Khoi & Ben Thanh)", "District 2 (Thao Dien)", "District 3", "District 5 (Chinatown / Cho Lon)", "Binh Thanh (Japan Town)"]},
            "Hanoi": {"lat": 21.0285, "lon": 105.8542, "localities": ["Old Quarter (Hoan Kiem)", "West Lake (Tay Ho)", "Ba Dinh", "Truc Bach", "French Quarter (Hai Ba Trung)"]},
            "Da Nang": {"lat": 16.0544, "lon": 108.2022, "localities": ["My Khe Beach Area", "Hai Chau (City Centre)", "An Thuong Tourist Area"]}
        }
    },
    "Worldwide / Other Custom Country": {
        "code": 0, "currency": "Dollar($)",
        "cities": {
            "Other / Custom City": {
                "lat": 20.0, "lon": 0.0,
                "localities": ["Downtown / City Center", "Commercial Market", "Beachfront Promenade", "Suburban Mall", "Old Town", "Financial District", "Other Area"]
            }
        }
    }
}
