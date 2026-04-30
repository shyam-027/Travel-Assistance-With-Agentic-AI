# Indian Cities Database with coordinates and tourist spots
CITIES_DB = {
    # North India
    "delhi": {"lat": 28.6139, "lon": 77.2090, "state": "Delhi", "type": "metro", "spots": ["Red Fort", "India Gate", "Qutub Minar", "Lotus Temple", "Humayun's Tomb", "Chandni Chowk", "Akshardham Temple"]},
    "manali": {"lat": 32.2396, "lon": 77.1887, "state": "Himachal Pradesh", "type": "hillstation", "spots": ["Solang Valley", "Hadimba Temple", "Rohtang Pass", "Old Manali", "Vashisht Hot Water Springs", "Jogini Falls", "Manali Sanctuary"]},
    "shimla": {"lat": 31.1048, "lon": 77.1734, "state": "Himachal Pradesh", "type": "hillstation", "spots": ["The Ridge", "Mall Road", "Jakhoo Temple", "Kufri", "Christ Church", "Summer Hill", "Green Valley"]},
    "dharamshala": {"lat": 32.2190, "lon": 76.3234, "state": "Himachal Pradesh", "type": "hillstation", "spots": ["McLeod Ganj", "Dalai Lama Temple", "Bhagsu Falls", "Triund Trek", "Kangra Fort", "War Memorial"]},
    "rishikesh": {"lat": 30.0869, "lon": 78.2676, "state": "Uttarakhand", "type": "spiritual", "spots": ["Lakshman Jhula", "Ram Jhula", "Triveni Ghat", "Neelkanth Mahadev Temple", "River Rafting", "Beatles Ashram", "Parmarth Niketan"]},
    "haridwar": {"lat": 29.9457, "lon": 78.1642, "state": "Uttarakhand", "type": "spiritual", "spots": ["Har Ki Pauri", "Mansa Devi Temple", "Chandi Devi Temple", "Ganga Aarti", "Daksha Mahadev Temple"]},
    "nainital": {"lat": 29.3803, "lon": 79.4637, "state": "Uttarakhand", "type": "hillstation", "spots": ["Naini Lake", "Naina Devi Temple", "Snow View Point", "Tiffin Top", "Mall Road", "Cave Garden", "Eco Cave Gardens"]},
    "mussoorie": {"lat": 30.4598, "lon": 78.0642, "state": "Uttarakhand", "type": "hillstation", "spots": ["Mall Road", "Gun Hill", "Kempty Falls", "Lal Tibba", "Company Garden", "Camel's Back Road"]},
    "jaipur": {"lat": 26.9124, "lon": 75.7873, "state": "Rajasthan", "type": "heritage", "spots": ["Hawa Mahal", "Amber Fort", "City Palace", "Jantar Mantar", "Nahargarh Fort", "Jaigarh Fort", "Albert Hall Museum", "Jal Mahal"]},
    "udaipur": {"lat": 24.5854, "lon": 73.7125, "state": "Rajasthan", "type": "heritage", "spots": ["Lake Pichola", "City Palace", "Jag Mandir", "Sahelion-ki-Bari", "Fateh Sagar Lake", "Vintage Car Museum", "Bagore-ki-Haveli"]},
    "jodhpur": {"lat": 26.2389, "lon": 73.0243, "state": "Rajasthan", "type": "heritage", "spots": ["Mehrangarh Fort", "Jaswant Thada", "Umaid Bhawan Palace", "Clock Tower", "Mandore Garden", "Rao Jodha Desert Park"]},
    "jaisalmer": {"lat": 26.9127, "lon": 70.9129, "state": "Rajasthan", "type": "desert", "spots": ["Jaisalmer Fort", "Sam Sand Dunes", "Patwon Ki Haveli", "Gadisar Lake", "Kuldhara Village", "Desert National Park"]},
    "pushkar": {"lat": 26.4905, "lon": 74.5522, "state": "Rajasthan", "type": "spiritual", "spots": ["Pushkar Lake", "Brahma Temple", "Savitri Temple", "Pushkar Camel Fair", "Varaha Temple", "Gurudwara Singh Sabha"]},
    "amritsar": {"lat": 31.6340, "lon": 74.8723, "state": "Punjab", "type": "spiritual", "spots": ["Golden Temple", "Jallianwala Bagh", "Wagah Border", "Durgiana Temple", "Gobindgarh Fort", "Partition Museum"]},
    
    # South India
    "chennai": {"lat": 13.0827, "lon": 80.2707, "state": "Tamil Nadu", "type": "metro", "spots": ["Marina Beach", "Kapaleeshwarar Temple", "Fort St. George", "Breezy Beach", "Government Museum", "Vandalur Zoo", "Elliot's Beach"]},
    "coimbatore": {"lat": 11.0168, "lon": 76.9558, "state": "Tamil Nadu", "type": "city", "spots": ["Marudamalai Temple", "Perur Patteeswarar Temple", "VOC Park", "Black Thunder Theme Park", "Isha Yoga Center", "Dhyanalinga Temple"]},
    "madurai": {"lat": 9.9252, "lon": 78.1198, "state": "Tamil Nadu", "type": "heritage", "spots": ["Meenakshi Amman Temple", "Thirumalai Nayakkar Palace", "Gandhi Museum", "Vaigai Dam", "Samarapalayam", "Koodal Azhagar Temple"]},
    "ooty": {"lat": 11.4102, "lon": 76.6950, "state": "Tamil Nadu", "type": "hillstation", "spots": ["Ooty Lake", "Doddabetta Peak", "Botanical Garden", "Rose Garden", "Avalanche Lake", "Wenlock Downs", "Pykara Lake"]},
    "kodaikanal": {"lat": 10.2381, "lon": 77.4891, "state": "Tamil Nadu", "type": "hillstation", "spots": ["Kodaikanal Lake", "Coaker's Walk", "Bryant Park", "Silver Cascade Falls", "Pillar Rocks", "Green Valley View", "Berijam Lake"]},
    "kanyakumari": {"lat": 8.0883, "lon": 77.5385, "state": "Tamil Nadu", "type": "coastal", "spots": ["Vivekananda Rock Memorial", "Thiruvalluvar Statue", "Kanyakumari Beach", "Sunrise/Sunset View", "Bhagavathy Amman Temple", "Gandhi Memorial"]},
    "bangalore": {"lat": 12.9716, "lon": 77.5946, "state": "Karnataka", "type": "metro", "spots": ["Lalbagh Garden", "Cubbon Park", "Bangalore Palace", "Tipu Sultan's Summer Palace", "Wonderla", "ISKCON Temple", "Bannerghatta Park"]},
    "mysore": {"lat": 12.2958, "lon": 76.6394, "state": "Karnataka", "type": "heritage", "spots": ["Mysore Palace", "Brindavan Gardens", "Chamundi Hill", "St. Philomena's Church", "Jaganmohan Palace", "Karanji Lake", "Mysore Zoo"]},
    "coorg": {"lat": 12.3375, "lon": 75.8069, "state": "Karnataka", "type": "hillstation", "spots": ["Abbey Falls", "Raja's Seat", "Talakaveri", "Dubare Elephant Camp", "Namdroling Monastery", "Iruppu Falls", "Mandalpatti"]},
    "gokarna": {"lat": 14.5458, "lon": 74.3161, "state": "Karnataka", "type": "coastal", "spots": ["Om Beach", "Kudle Beach", "Mahabaleshwar Temple", "Paradise Beach", "Half Moon Beach", "Yana Caves", "Mirjan Fort"]},
    "hampi": {"lat": 15.3350, "lon": 76.4600, "state": "Karnataka", "type": "heritage", "spots": ["Virupaksha Temple", "Vittala Temple", "Hampi Bazaar", "Elephant Stables", "Lotus Mahal", "Matanga Hill", "Queen's Bath"]},
    "hyderabad": {"lat": 17.3850, "lon": 78.4867, "state": "Telangana", "type": "metro", "spots": ["Charminar", "Golconda Fort", "Hussain Sagar", "Ramoji Film City", "Salar Jung Museum", "Birla Mandir", "Qutb Shahi Tombs"]},
    "vizag": {"lat": 17.6868, "lon": 83.2185, "state": "Andhra Pradesh", "type": "coastal", "spots": ["RK Beach", "Kailasagiri", "Submarine Museum", "Araku Valley", "Borra Caves", "Simhachalam Temple", "Yarada Beach"]},
    "kerala": {"lat": 10.8505, "lon": 76.2711, "state": "Kerala", "type": "backwaters", "spots": ["Munnar Tea Gardens", "Alleppey Backwaters", "Thekkady", "Wayanad", "Kovalam Beach", "Varkala Beach", "Athirappilly Falls", "Fort Kochi"]},
    "munnar": {"lat": 10.0891, "lon": 77.0593, "state": "Kerala", "type": "hillstation", "spots": ["Tea Museum", "Mattupetty Dam", "Echo Point", "Kundala Lake", "Anamudi Peak", "Lakkam Waterfalls", "Top Station"]},
    "alleppey": {"lat": 9.4981, "lon": 76.3388, "state": "Kerala", "type": "backwaters", "spots": ["Backwaters", "Houseboat Cruise", "Alappuzha Beach", "Pathiramanal Island", "Kuttanad", "Ambalappuzha Temple"]},
    "wayanad": {"lat": 11.6854, "lon": 76.1127, "state": "Kerala", "type": "hillstation", "spots": ["Edakkal Caves", "Chembra Peak", "Banasura Sagar Dam", "Soochipara Falls", "Kuruva Island", "Pookode Lake", "Muthanga Wildlife"]},
    "pondicherry": {"lat": 11.9141, "lon": 79.8145, "state": "Puducherry", "type": "coastal", "spots": ["Promenade Beach", "Auroville", "Sri Aurobindo Ashram", "French Quarter", "Paradise Beach", "Chunnambar Boat House", "Bharati Park"]},
    
    # West India
    "mumbai": {"lat": 19.0760, "lon": 72.8777, "state": "Maharashtra", "type": "metro", "spots": ["Gateway of India", "Marine Drive", "Juhu Beach", "Elephanta Caves", "Bandra-Worli Sealink", "Haji Ali Dargah", "Sanjay Gandhi Park", "Colaba Causeway"]},
    "pune": {"lat": 18.5204, "lon": 73.8567, "state": "Maharashtra", "type": "city", "spots": ["Shaniwar Wada", "Aga Khan Palace", "Sinhagad Fort", "Lonavala", "Khandala", "Raja Dinkar Kelkar Museum"]},
    "lonavala": {"lat": 18.7489, "lon": 73.4056, "state": "Maharashtra", "type": "hillstation", "spots": ["Tiger's Leap", "Lion's Point", "Bhushi Dam", "Karla Caves", "Rajmachi Fort", "Pawna Lake", "Imagica Theme Park"]},
    "mahabaleshwar": {"lat": 17.9309, "lon": 73.6638, "state": "Maharashtra", "type": "hillstation", "spots": ["Venna Lake", "Arthur's Seat", "Pratapgad Fort", "Lingmala Falls", "Kate's Point", "Elephant's Head Point", "Panchgani"]},
    "goa": {"lat": 15.2993, "lon": 74.1240, "state": "Goa", "type": "beach", "spots": ["Baga Beach", "Calangute Beach", "Fort Aguada", "Basilica of Bom Jesus", "Anjuna Beach", "Palolem Beach", "Dudhsagar Falls", "Chapora Fort"]},
    "ahmedabad": {"lat": 23.0225, "lon": 72.5714, "state": "Gujarat", "type": "metro", "spots": ["Sabarmati Ashram", "Kankaria Lake", "Adalaj Stepwell", "Science City", "Jama Masjid", "Sidi Saiyyed Mosque", "Modhera Sun Temple"]},
    "surat": {"lat": 21.1702, "lon": 72.8311, "state": "Gujarat", "type": "city", "spots": ["Dumas Beach", "Sarthana Nature Park", "Dutch Garden", "Suvali Beach", "Gopi Talav"]},
    "diu": {"lat": 20.7192, "lon": 70.9909, "state": "Diu", "type": "beach", "spots": ["Nagoa Beach", "Diu Fort", "Gangeshwar Temple", "Naida Caves", "Museum", "Jallandhar Beach", "Chakratirth Beach"]},
    
    # East India
    "kolkata": {"lat": 22.5726, "lon": 88.3639, "state": "West Bengal", "type": "metro", "spots": ["Howrah Bridge", "Victoria Memorial", "Dakshineswar Kali Temple", "Park Street", "Indian Museum", "Kalighat Temple", "Eden Gardens", "Science City"]},
    "darjeeling": {"lat": 27.0416, "lon": 88.2637, "state": "West Bengal", "type": "hillstation", "spots": ["Tiger Hill", "Darjeeling Himalayan Railway", "Batasia Loop", "Padmaja Naidu Park", "Mahakal Temple", "Tea Gardens", "Peace Pagoda"]},
    "gangtok": {"lat": 27.3358, "lon": 88.6154, "state": "Sikkim", "type": "hillstation", "spots": ["MG Marg", "Rumtek Monastery", "Tsomgo Lake", "Nathula Pass", "Banjhakri Falls", "Ganesh Tok", "Hanuman Tok"]},
    "bhubaneswar": {"lat": 20.2961, "lon": 85.8245, "state": "Odisha", "type": "heritage", "spots": ["Lingaraj Temple", "Udayagiri Khandagiri Caves", "Nandankanan Zoo", "Puri Beach", "Konark Sun Temple", "Dhauli Shanti Stupa"]},
    "puri": {"lat": 19.8135, "lon": 85.8312, "state": "Odisha", "type": "coastal", "spots": ["Jagannath Temple", "Puri Beach", "Konark Sun Temple", "Chilika Lake", "Gundicha Temple", "Sudarshan Craft Museum"]},
    "shillong": {"lat": 25.5788, "lon": 91.8933, "state": "Meghalaya", "type": "hillstation", "spots": ["Elephant Falls", "Laitlum Canyons", "Ward's Lake", "Shillong Peak", "Umiam Lake", "Don Bosco Museum", "Mary Help Church"]},
    
    # Central India
    "bhopal": {"lat": 23.2599, "lon": 77.4126, "state": "Madhya Pradesh", "type": "city", "spots": ["Upper Lake", "Sanchi Stupa", "Bhimbetka Caves", "Taj-ul-Masjid", "Van Vihar Park", "Birla Mandir"]},
    "indore": {"lat": 22.7196, "lon": 75.8577, "state": "Madhya Pradesh", "type": "city", "spots": ["Rajwada Palace", "Lal Bagh Palace", "Sarafa Bazaar", "Patalpani Falls", "Kanch Mandir", "Khajrana Ganesh Temple"]},
    "khajuraho": {"lat": 24.8318, "lon": 79.9199, "state": "Madhya Pradesh", "type": "heritage", "spots": ["Western Group of Temples", "Eastern Group Temples", "Khajuraho Dance Festival", "Raneh Falls", "Archaeological Museum"]}
}

class DataAgent:
    """Agent responsible for managing city data and coordinates"""
    
    @staticmethod
    def get_city_data(city_name):
        """Get city data from database"""
        city_name = city_name.lower().strip()
        if city_name in CITIES_DB:
            return CITIES_DB[city_name]
        for key, value in CITIES_DB.items():
            if key in city_name or city_name in key:
                return value
        return {"lat": 20.5937, "lon": 78.9629, "state": "India", "type": "unknown", 
                "spots": ["Local Market", "Temple", "Park", "Museum", "Garden"]}
    
    @staticmethod
    def get_all_cities():
        """Get list of all cities"""
        return list(CITIES_DB.keys())
    
    @staticmethod
    def get_popular_destinations():
        """Get popular destinations"""
        return ["Goa", "Manali", "Jaipur", "Ooty", "Mumbai", "Kerala", "Pondicherry", "Shimla"]
    
    @staticmethod
    def get_major_origins():
        """Get major cities for origin"""
        return ["Chennai", "Mumbai", "Delhi", "Bangalore", "Kolkata", "Hyderabad", "Pune", "Ahmedabad"]