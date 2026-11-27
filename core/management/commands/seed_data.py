from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
import random

User = get_user_model()

CUISINES = [
    ('South Indian', '🥘', 1), ('North Indian', '🍛', 2), ('Chinese', '🥡', 3),
    ('Italian', '🍝', 4), ('Continental', '🥗', 5), ('Japanese', '🍣', 6),
    ('Mexican', '🌮', 7), ('Seafood', '🦞', 8),
]

COVER_IMAGES = [
    'https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=800',
    'https://images.unsplash.com/photo-1555396273-367ea4eb4db5?w=800',
    'https://images.unsplash.com/photo-1514933651103-005eec06c04b?w=800',
    'https://images.unsplash.com/photo-1552566626-52f8b828add9?w=800',
    'https://images.unsplash.com/photo-1544148103-0773bf10d330?w=800',
    'https://images.unsplash.com/photo-1559339352-11d035aa65de?w=800',
    'https://images.unsplash.com/photo-1414235077428-338989a2e8c0?w=800',
    'https://images.unsplash.com/photo-1537047902294-62a40c20a6ae?w=800',
    'https://images.unsplash.com/photo-1590846406792-0adc7f938f1d?w=800',
    'https://images.unsplash.com/photo-1578474846511-04ba529f0b88?w=800',
]

RESTAURANTS = [
    # ── South Indian ──────────────────────────────────────────────────────────
    {
        'name': 'The Madras Kitchen', 'city': 'Chennai', 'neighborhood': 'Anna Nagar',
        'address': '42, 6th Avenue, Anna Nagar', 'state': 'Tamil Nadu', 'pincode': '600040',
        'tagline': 'Heirloom Chettinad and coastal Tamil recipes',
        'description': 'Authentic South Indian cuisine celebrating the flavours of Tamil Nadu with stone-ground spices and filter coffee.',
        'price_range': 'mid', 'cuisines': ['South Indian', 'Seafood'],
        'avg_rating': 4.7, 'total_reviews': 285, 'is_featured': True,
        'features': {'has_parking': True, 'has_wifi': True, 'is_wheelchair_accessible': True, 'is_kid_friendly': True},
        'tables': [
            ('1', 4, 'standard', 1, 'A'), ('2', 2, 'window', 1, 'A'),
            ('3', 6, 'booth', 1, 'B'), ('4', 4, 'standard', 1, 'B'), ('5', 8, 'private', 2, 'P'),
        ],
    },
    {
        'name': 'Dakshin Courtyard', 'city': 'Chennai', 'neighborhood': 'Mylapore',
        'address': '18, Luz Church Road, Mylapore', 'state': 'Tamil Nadu', 'pincode': '600004',
        'tagline': 'Banana-leaf feasts under heritage courtyard arches',
        'description': 'Classic Tamil, Kerala, and Andhra dishes served in an airy terracotta courtyard near Kapaleeshwarar Temple.',
        'price_range': 'mid', 'cuisines': ['South Indian'],
        'avg_rating': 4.6, 'total_reviews': 194, 'is_featured': False,
        'features': {'has_parking': True, 'has_outdoor_seating': True, 'is_kid_friendly': True, 'is_wheelchair_accessible': True},
        'tables': [
            ('1', 2, 'window', 1, 'A'), ('2', 4, 'outdoor', 1, 'O'),
            ('3', 6, 'round', 1, 'B'), ('4', 4, 'standard', 1, 'A'), ('5', 10, 'private', 2, 'P'),
        ],
    },
    {
        'name': 'Malabar Spice House', 'city': 'Chennai', 'neighborhood': 'Adyar',
        'address': '7, Gandhi Nagar 1st Main Road, Adyar', 'state': 'Tamil Nadu', 'pincode': '600020',
        'tagline': 'Coastal Kerala classics and wood-roasted spices',
        'description': 'Fragrant appams, Malabar parotta, and coconut-kissed curries in a serene garden bungalow in Adyar.',
        'price_range': 'fine', 'cuisines': ['South Indian', 'Seafood'],
        'avg_rating': 4.8, 'total_reviews': 240, 'is_featured': True,
        'features': {'has_outdoor_seating': True, 'has_wifi': True, 'has_private_dining': True},
        'tables': [
            ('1', 2, 'window', 1, 'A'), ('2', 4, 'outdoor', 1, 'O'),
            ('3', 4, 'standard', 1, 'A'), ('4', 6, 'booth', 1, 'B'), ('5', 8, 'private', 2, 'P'),
        ],
    },
    {
        'name': 'Tanjore Tiffin Room', 'city': 'Chennai', 'neighborhood': 'T. Nagar',
        'address': '14, Habibullah Road, T. Nagar', 'state': 'Tamil Nadu', 'pincode': '600017',
        'tagline': 'Warm South Indian comfort meets craft beverages',
        'description': 'Homestyle Tamilian dishes paired with botanical infusions in a cosy vintage bungalow in T. Nagar.',
        'price_range': 'fine', 'cuisines': ['South Indian'],
        'avg_rating': 4.5, 'total_reviews': 312, 'is_featured': False,
        'features': {'has_bar': True, 'has_wifi': True, 'has_valet': True, 'has_outdoor_seating': True},
        'tables': [
            ('1', 2, 'bar', 1, 'Bar'), ('2', 2, 'window', 1, 'A'),
            ('3', 4, 'outdoor', 1, 'O'), ('4', 6, 'booth', 1, 'B'), ('5', 4, 'standard', 1, 'A'),
        ],
    },
    # ── North Indian ──────────────────────────────────────────────────────────
    {
        'name': 'Bukhara Garden', 'city': 'Chennai', 'neighborhood': 'Teynampet',
        'address': '100, Anna Salai, Teynampet', 'state': 'Tamil Nadu', 'pincode': '600018',
        'tagline': 'Slow-simmered dals and live charcoal tandoors',
        'description': 'Robust North Indian cuisine. Our clay tandoor burns through the night for smoky kebabs and naans.',
        'price_range': 'fine', 'cuisines': ['North Indian'],
        'avg_rating': 4.7, 'total_reviews': 350, 'is_featured': True,
        'features': {'has_parking': True, 'has_outdoor_seating': True, 'has_bar': True, 'has_valet': True},
        'tables': [
            ('1', 2, 'window', 1, 'A'), ('2', 4, 'standard', 1, 'A'),
            ('3', 4, 'standard', 1, 'B'), ('4', 8, 'private', 2, 'P'), ('5', 6, 'outdoor', 1, 'O'),
        ],
    },
    {
        'name': 'Dilli Darbar', 'city': 'Chennai', 'neighborhood': 'Egmore',
        'address': '24, Pantheon Road, Egmore', 'state': 'Tamil Nadu', 'pincode': '600008',
        'tagline': 'Royal Mughlai flavours in the heart of Egmore',
        'description': 'Velvety butter chicken, seekh kebabs, and saffron biryanis crafted with century-old spice blends.',
        'price_range': 'mid', 'cuisines': ['North Indian'],
        'avg_rating': 4.6, 'total_reviews': 410, 'is_featured': False,
        'features': {'has_wifi': True, 'is_kid_friendly': True, 'accepts_large_groups': True},
        'tables': [
            ('1', 2, 'standard', 1, 'A'), ('2', 4, 'booth', 1, 'A'),
            ('3', 6, 'round', 1, 'B'), ('4', 4, 'window', 1, 'A'), ('5', 10, 'private', 2, 'P'),
        ],
    },
    {
        'name': 'Haveli Heritage', 'city': 'Chennai', 'neighborhood': 'Gopalapuram',
        'address': '9, Cathedral Road, Gopalapuram', 'state': 'Tamil Nadu', 'pincode': '600086',
        'tagline': 'Rajasthani royalty served under candlelit arches',
        'description': 'Dal baati churma, smoky paneer tikka, and royal thalis inside an ornate sandstone-inspired dining hall.',
        'price_range': 'luxury', 'cuisines': ['North Indian'],
        'avg_rating': 4.9, 'total_reviews': 275, 'is_featured': True,
        'features': {'has_parking': True, 'has_valet': True, 'has_private_dining': True, 'has_outdoor_seating': True},
        'tables': [
            ('1', 2, 'window', 1, 'A'), ('2', 4, 'outdoor', 1, 'O'),
            ('3', 6, 'round', 1, 'B'), ('4', 8, 'private', 2, 'P'), ('5', 12, 'private', 2, 'P'),
        ],
    },
    {
        'name': 'Pind Balluchi Grill', 'city': 'Chennai', 'neighborhood': 'Velachery',
        'address': '45, 100 Feet Bypass Road, Velachery', 'state': 'Tamil Nadu', 'pincode': '600042',
        'tagline': 'Hearty Punjabi dhaba spirit in a modern bistro',
        'description': 'Tandoori platters, sarson ka saag, and kulhad lassi in a lively family-friendly setting.',
        'price_range': 'budget', 'cuisines': ['North Indian'],
        'avg_rating': 4.3, 'total_reviews': 180, 'is_featured': False,
        'features': {'has_parking': True, 'is_kid_friendly': True, 'accepts_large_groups': True, 'is_wheelchair_accessible': True},
        'tables': [
            ('1', 2, 'standard', 1, 'A'), ('2', 4, 'booth', 1, 'A'),
            ('3', 6, 'round', 1, 'B'), ('4', 4, 'standard', 1, 'B'), ('5', 8, 'standard', 1, 'C'),
        ],
    },
    # ── Chinese ───────────────────────────────────────────────────────────────
    {
        'name': 'Dragon Palace', 'city': 'Chennai', 'neighborhood': 'Royapettah',
        'address': '17, Whites Road, Royapettah', 'state': 'Tamil Nadu', 'pincode': '600014',
        'tagline': 'Imperial Cantonese dim sum and fiery Schezwan',
        'description': 'Dim sum carts, crispy duck, and hand-pulled wok noodles in an opulent red-and-gold dining room.',
        'price_range': 'mid', 'cuisines': ['Chinese'],
        'avg_rating': 4.5, 'total_reviews': 230, 'is_featured': False,
        'features': {'has_parking': True, 'has_wifi': True, 'accepts_large_groups': True, 'is_kid_friendly': True},
        'tables': [
            ('1', 4, 'standard', 1, 'A'), ('2', 4, 'standard', 1, 'A'),
            ('3', 8, 'round', 1, 'B'), ('4', 6, 'booth', 1, 'B'), ('5', 4, 'private', 2, 'P'),
        ],
    },
    {
        'name': 'Tangra Wok House', 'city': 'Chennai', 'neighborhood': 'Kilpauk',
        'address': '55, Poonamallee High Road, Kilpauk', 'state': 'Tamil Nadu', 'pincode': '600010',
        'tagline': 'Legendary Indo-Chinese wok-tossed classics',
        'description': 'Chilli chicken, crispy fried wontons, and smoky Hakka noodles celebrating classic Chinatown flavours.',
        'price_range': 'budget', 'cuisines': ['Chinese'],
        'avg_rating': 4.4, 'total_reviews': 315, 'is_featured': False,
        'features': {'has_wifi': True, 'is_kid_friendly': True, 'accepts_large_groups': True},
        'tables': [
            ('1', 2, 'standard', 1, 'A'), ('2', 4, 'booth', 1, 'A'),
            ('3', 6, 'round', 1, 'B'), ('4', 4, 'window', 1, 'A'), ('5', 8, 'round', 1, 'B'),
        ],
    },
    {
        'name': 'Jade Lantern', 'city': 'Chennai', 'neighborhood': 'Guindy',
        'address': '32, Sardar Patel Road, Guindy', 'state': 'Tamil Nadu', 'pincode': '600032',
        'tagline': 'Contemporary Sichuan dining and tea pairings',
        'description': 'Truffle edamame dumplings, mapo tofu, and smoked tea mocktails in a moody lantern-lit space.',
        'price_range': 'luxury', 'cuisines': ['Chinese', 'Japanese'],
        'avg_rating': 4.8, 'total_reviews': 198, 'is_featured': True,
        'features': {'has_valet': True, 'has_bar': True, 'has_private_dining': True, 'has_wifi': True},
        'tables': [
            ('1', 2, 'bar', 1, 'Bar'), ('2', 2, 'window', 1, 'A'),
            ('3', 4, 'booth', 1, 'A'), ('4', 6, 'round', 1, 'B'), ('5', 10, 'private', 2, 'P'),
        ],
    },
    {
        'name': 'Bamboo Pavilion', 'city': 'Chennai', 'neighborhood': 'Nungambakkam',
        'address': '12, Khader Nawaz Khan Road, Nungambakkam', 'state': 'Tamil Nadu', 'pincode': '600034',
        'tagline': 'Artisanal dim sum and clay-pot specialities',
        'description': 'Fresh steamed bao, roasted garlic greens, and Schezwan hotpots served in tranquil bamboo-lined booths.',
        'price_range': 'mid', 'cuisines': ['Chinese'],
        'avg_rating': 4.4, 'total_reviews': 142, 'is_featured': False,
        'features': {'has_parking': True, 'has_wifi': True, 'is_wheelchair_accessible': True},
        'tables': [
            ('1', 2, 'window', 1, 'A'), ('2', 4, 'booth', 1, 'A'),
            ('3', 4, 'standard', 1, 'B'), ('4', 6, 'round', 1, 'B'), ('5', 8, 'private', 2, 'P'),
        ],
    },
    # ── Italian ───────────────────────────────────────────────────────────────
    {
        'name': 'Trattoria Roma', 'city': 'Chennai', 'neighborhood': 'Vadapalani',
        'address': '28, Arcot Road, Vadapalani', 'state': 'Tamil Nadu', 'pincode': '600026',
        'tagline': 'Hand-rolled pasta and wood-fired Neapolitan pies',
        'description': 'Rustic Italian warmth. Fresh pasta made daily with imported San Marzano tomatoes and aged parmesan.',
        'price_range': 'fine', 'cuisines': ['Italian', 'Continental'],
        'avg_rating': 4.6, 'total_reviews': 265, 'is_featured': True,
        'features': {'has_wifi': True, 'has_outdoor_seating': True, 'has_bar': True},
        'tables': [
            ('1', 4, 'standard', 1, 'A'), ('2', 2, 'window', 1, 'A'),
            ('3', 4, 'outdoor', 1, 'O'), ('4', 6, 'booth', 1, 'B'), ('5', 4, 'standard', 1, 'B'),
        ],
    },
    {
        'name': 'Osteria Bella Vista', 'city': 'Chennai', 'neighborhood': 'Neelankarai (ECR)',
        'address': '31, East Coast Road, Neelankarai', 'state': 'Tamil Nadu', 'pincode': '600115',
        'tagline': 'Coastal Tuscan cuisine overlooking the bay',
        'description': 'Burrata salads, black truffle tagliolini, and tiramisu paired with curated sparkling infusions.',
        'price_range': 'luxury', 'cuisines': ['Italian'],
        'avg_rating': 4.8, 'total_reviews': 220, 'is_featured': True,
        'features': {'has_valet': True, 'has_bar': True, 'has_private_dining': True, 'is_wheelchair_accessible': True},
        'tables': [
            ('1', 2, 'window', 1, 'A'), ('2', 2, 'window', 1, 'A'),
            ('3', 4, 'standard', 1, 'B'), ('4', 6, 'booth', 1, 'B'), ('5', 8, 'private', 2, 'P'),
        ],
    },
    {
        'name': 'Napoli Woodfire', 'city': 'Chennai', 'neighborhood': 'Sholinganallur (OMR)',
        'address': '80, Rajiv Gandhi Salai (OMR), Sholinganallur', 'state': 'Tamil Nadu', 'pincode': '600119',
        'tagline': '48-hour fermented sourdough pizza and gelato',
        'description': 'Blistered Neapolitan crusts straight from our oak-fired oven alongside creamy risottos.',
        'price_range': 'mid', 'cuisines': ['Italian'],
        'avg_rating': 4.5, 'total_reviews': 340, 'is_featured': False,
        'features': {'has_wifi': True, 'has_outdoor_seating': True, 'is_kid_friendly': True},
        'tables': [
            ('1', 2, 'outdoor', 1, 'O'), ('2', 4, 'outdoor', 1, 'O'),
            ('3', 4, 'standard', 1, 'A'), ('4', 6, 'booth', 1, 'B'), ('5', 2, 'high_top', 1, 'Bar'),
        ],
    },
    {
        'name': 'Amalfi Terrace', 'city': 'Chennai', 'neighborhood': 'Thiruvanmiyur',
        'address': '104, LB Road, Thiruvanmiyur', 'state': 'Tamil Nadu', 'pincode': '600041',
        'tagline': 'Breezy rooftop Italian dining near the beach',
        'description': 'Sun-drenched rooftop plates of gnocchi, wood-fired calzones, and classic espresso panna cotta.',
        'price_range': 'mid', 'cuisines': ['Italian', 'Continental'],
        'avg_rating': 4.4, 'total_reviews': 165, 'is_featured': False,
        'features': {'has_parking': True, 'has_outdoor_seating': True, 'has_wifi': True, 'has_bar': True},
        'tables': [
            ('1', 2, 'outdoor', 2, 'R'), ('2', 4, 'outdoor', 2, 'R'),
            ('3', 4, 'window', 1, 'A'), ('4', 6, 'standard', 1, 'B'), ('5', 8, 'private', 1, 'P'),
        ],
    },
    # ── Continental ───────────────────────────────────────────────────────────
    {
        'name': 'The Verandah Bistro', 'city': 'Chennai', 'neighborhood': 'Kodambakkam',
        'address': '22, Kodambakkam High Road', 'state': 'Tamil Nadu', 'pincode': '600024',
        'tagline': 'All-day European brunch and candlelit grills',
        'description': 'Eggs Benedict, herb-crusted fish, and artisanal steaks served in a glasshouse surrounded by trees.',
        'price_range': 'fine', 'cuisines': ['Continental'],
        'avg_rating': 4.7, 'total_reviews': 290, 'is_featured': True,
        'features': {'has_parking': True, 'has_outdoor_seating': True, 'has_bar': True, 'has_wifi': True},
        'tables': [
            ('1', 2, 'window', 1, 'A'), ('2', 4, 'outdoor', 1, 'O'),
            ('3', 4, 'standard', 1, 'A'), ('4', 6, 'booth', 1, 'B'), ('5', 8, 'private', 2, 'P'),
        ],
    },
    {
        'name': 'Saffron & Sage', 'city': 'Chennai', 'neighborhood': 'Boat Club Road',
        'address': '15, Boat Club Road, RA Puram', 'state': 'Tamil Nadu', 'pincode': '600028',
        'tagline': 'Modern European tasting menus in RA Puram',
        'description': 'Seasonal tasting plates, slow-braised lamb shanks, and curated desserts in an elegant setting.',
        'price_range': 'luxury', 'cuisines': ['Continental'],
        'avg_rating': 4.8, 'total_reviews': 210, 'is_featured': True,
        'features': {'has_valet': True, 'has_outdoor_seating': True, 'has_bar': True, 'has_private_dining': True},
        'tables': [
            ('1', 2, 'outdoor', 2, 'R'), ('2', 2, 'window', 1, 'A'),
            ('3', 4, 'outdoor', 2, 'R'), ('4', 6, 'standard', 1, 'B'), ('5', 10, 'private', 2, 'P'),
        ],
    },
    {
        'name': 'Le Petit Jardin', 'city': 'Chennai', 'neighborhood': 'Ashok Nagar',
        'address': '8, 10th Avenue, Ashok Nagar', 'state': 'Tamil Nadu', 'pincode': '600083',
        'tagline': 'French-inspired café plates and warm pastries',
        'description': 'Quiche, ratatouille, and herb-roasted chicken in a quiet garden bungalow in Ashok Nagar.',
        'price_range': 'mid', 'cuisines': ['Continental'],
        'avg_rating': 4.5, 'total_reviews': 176, 'is_featured': False,
        'features': {'has_wifi': True, 'has_outdoor_seating': True, 'is_wheelchair_accessible': True},
        'tables': [
            ('1', 2, 'window', 1, 'A'), ('2', 2, 'outdoor', 1, 'O'),
            ('3', 4, 'outdoor', 1, 'O'), ('4', 4, 'standard', 1, 'A'), ('5', 6, 'round', 1, 'B'),
        ],
    },
    {
        'name': 'Copper Kettle Grill', 'city': 'Chennai', 'neighborhood': 'Porur',
        'address': '64, Mount Poonamallee Road, Porur', 'state': 'Tamil Nadu', 'pincode': '600116',
        'tagline': 'Wood-grilled steaks, burgers, and comfort soups',
        'description': 'Relaxed continental fare with sizzling platters, mac and cheese, and freshly baked sourdough.',
        'price_range': 'budget', 'cuisines': ['Continental'],
        'avg_rating': 4.2, 'total_reviews': 155, 'is_featured': False,
        'features': {'has_parking': True, 'has_wifi': True, 'is_kid_friendly': True},
        'tables': [
            ('1', 2, 'standard', 1, 'A'), ('2', 4, 'booth', 1, 'A'),
            ('3', 4, 'standard', 1, 'B'), ('4', 6, 'booth', 1, 'B'), ('5', 2, 'high_top', 1, 'C'),
        ],
    },
    # ── Japanese ──────────────────────────────────────────────────────────────
    {
        'name': 'Sakura House', 'city': 'Chennai', 'neighborhood': 'Alwarpet',
        'address': '3, TTK Road, Alwarpet', 'state': 'Tamil Nadu', 'pincode': '600018',
        'tagline': 'Edomae sushi counter and robata grill',
        'description': 'Tokyo-trained chefs bring authentic sushi, sashimi, and charcoal robatayaki to Alwarpet.',
        'price_range': 'luxury', 'cuisines': ['Japanese'],
        'avg_rating': 4.9, 'total_reviews': 260, 'is_featured': True,
        'features': {'has_wifi': True, 'has_bar': True, 'has_private_dining': True, 'has_valet': True},
        'tables': [
            ('1', 2, 'bar', 1, 'Bar'), ('2', 2, 'window', 1, 'A'),
            ('3', 4, 'standard', 1, 'A'), ('4', 6, 'private', 2, 'P'), ('5', 2, 'window', 1, 'B'),
        ],
    },
    {
        'name': 'Kuro Ramen Bar', 'city': 'Chennai', 'neighborhood': 'Perungudi (OMR)',
        'address': '45, OMR Main Road, Perungudi', 'state': 'Tamil Nadu', 'pincode': '600096',
        'tagline': '18-hour slow-simmered broth and crispy gyoza',
        'description': 'Steaming bowls of ramen, katsu curry, and matcha desserts in an intimate Tokyo-style bar.',
        'price_range': 'mid', 'cuisines': ['Japanese'],
        'avg_rating': 4.6, 'total_reviews': 320, 'is_featured': False,
        'features': {'has_wifi': True, 'is_wheelchair_accessible': True},
        'tables': [
            ('1', 2, 'bar', 1, 'Bar'), ('2', 2, 'high_top', 1, 'A'),
            ('3', 4, 'booth', 1, 'A'), ('4', 4, 'standard', 1, 'B'), ('5', 6, 'booth', 1, 'B'),
        ],
    },
    {
        'name': 'Zen Izakaya', 'city': 'Chennai', 'neighborhood': 'K.K. Nagar',
        'address': '19, PT Rajan Salai, K.K. Nagar', 'state': 'Tamil Nadu', 'pincode': '600078',
        'tagline': 'Yakitori skewers, donburi bowls, and sashimi',
        'description': 'Energetic Japanese gastropub serving skewers off binchotan charcoal alongside artisanal sushi rolls.',
        'price_range': 'fine', 'cuisines': ['Japanese'],
        'avg_rating': 4.7, 'total_reviews': 185, 'is_featured': False,
        'features': {'has_bar': True, 'has_wifi': True, 'has_private_dining': True, 'has_parking': True},
        'tables': [
            ('1', 2, 'bar', 1, 'Bar'), ('2', 4, 'standard', 1, 'A'),
            ('3', 4, 'window', 1, 'A'), ('4', 6, 'private', 2, 'P'), ('5', 2, 'high_top', 1, 'B'),
        ],
    },
    {
        'name': 'Okinawa Kitchen', 'city': 'Chennai', 'neighborhood': 'Mogappair',
        'address': '11, Nolambur Main Road, Mogappair West', 'state': 'Tamil Nadu', 'pincode': '600037',
        'tagline': 'Minimalist teppanyaki and handcrafted sushi',
        'description': 'Live teppan counters, crisp tempura, and fresh seafood nigiri in a serene zen dining room.',
        'price_range': 'fine', 'cuisines': ['Japanese', 'Seafood'],
        'avg_rating': 4.6, 'total_reviews': 148, 'is_featured': False,
        'features': {'has_parking': True, 'has_valet': True, 'has_private_dining': True, 'is_wheelchair_accessible': True},
        'tables': [
            ('1', 2, 'bar', 1, 'Bar'), ('2', 4, 'standard', 1, 'A'),
            ('3', 4, 'window', 1, 'A'), ('4', 8, 'private', 2, 'P'), ('5', 6, 'round', 1, 'B'),
        ],
    },
    # ── Mexican ───────────────────────────────────────────────────────────────
    {
        'name': 'Casa Guadalajara', 'city': 'Chennai', 'neighborhood': 'Injambakkam (ECR)',
        'address': '52, East Coast Road, Injambakkam', 'state': 'Tamil Nadu', 'pincode': '600115',
        'tagline': 'Heirloom corn tacos, tableside guac, and churros',
        'description': 'Vibrant Mexican cantina serving slow-braised tacos, enchiladas verdes, and warm cinnamon churros.',
        'price_range': 'mid', 'cuisines': ['Mexican'],
        'avg_rating': 4.5, 'total_reviews': 215, 'is_featured': True,
        'features': {'has_bar': True, 'has_wifi': True, 'has_outdoor_seating': True, 'accepts_large_groups': True},
        'tables': [
            ('1', 2, 'bar', 1, 'Bar'), ('2', 4, 'outdoor', 1, 'O'),
            ('3', 4, 'booth', 1, 'A'), ('4', 6, 'round', 1, 'B'), ('5', 8, 'standard', 1, 'B'),
        ],
    },
    {
        'name': 'El Fuego Cantina', 'city': 'Chennai', 'neighborhood': 'Tambaram',
        'address': '27, GST Road, Tambaram West', 'state': 'Tamil Nadu', 'pincode': '600045',
        'tagline': 'Smoky chipotle grills and street-style quesadillas',
        'description': 'Freshly pressed tortillas, loaded nachos, and smoky fajitas in a lively patio hangout.',
        'price_range': 'budget', 'cuisines': ['Mexican'],
        'avg_rating': 4.3, 'total_reviews': 260, 'is_featured': False,
        'features': {'has_wifi': True, 'has_outdoor_seating': True, 'is_kid_friendly': True},
        'tables': [
            ('1', 2, 'high_top', 1, 'A'), ('2', 4, 'outdoor', 1, 'O'),
            ('3', 4, 'standard', 1, 'A'), ('4', 6, 'booth', 1, 'B'), ('5', 6, 'outdoor', 1, 'O'),
        ],
    },
    {
        'name': 'Azteca Rooftop', 'city': 'Chennai', 'neighborhood': 'Chromepet',
        'address': '19, CLC Works Road, Chromepet', 'state': 'Tamil Nadu', 'pincode': '600044',
        'tagline': 'Oaxacan moles and sunset mocktail flights',
        'description': 'Chef-crafted moles, crispy tostadas, and sizzling fajita platters on a breezy rooftop.',
        'price_range': 'fine', 'cuisines': ['Mexican'],
        'avg_rating': 4.6, 'total_reviews': 190, 'is_featured': False,
        'features': {'has_bar': True, 'has_outdoor_seating': True, 'has_wifi': True},
        'tables': [
            ('1', 2, 'outdoor', 2, 'R'), ('2', 4, 'outdoor', 2, 'R'),
            ('3', 4, 'window', 1, 'A'), ('4', 6, 'booth', 1, 'B'), ('5', 8, 'private', 2, 'P'),
        ],
    },
    # ── Seafood ───────────────────────────────────────────────────────────────
    {
        'name': 'The Coral Shack', 'city': 'Chennai', 'neighborhood': 'Royapuram',
        'address': '6, Ennore High Road, Royapuram', 'state': 'Tamil Nadu', 'pincode': '600013',
        'tagline': 'Catch-of-the-day grills straight from Kasimedu',
        'description': 'Fresh prawn curry, butter-garlic crab, and charcoal-grilled pomfret sourced daily from Kasimedu harbour.',
        'price_range': 'mid', 'cuisines': ['Seafood', 'South Indian'],
        'avg_rating': 4.7, 'total_reviews': 380, 'is_featured': True,
        'features': {'has_outdoor_seating': True, 'has_bar': True, 'has_parking': True, 'is_kid_friendly': True},
        'tables': [
            ('1', 2, 'outdoor', 1, 'O'), ('2', 4, 'outdoor', 1, 'O'),
            ('3', 6, 'outdoor', 1, 'O'), ('4', 4, 'standard', 1, 'A'), ('5', 8, 'round', 1, 'B'),
        ],
    },
    {
        'name': 'Marina Bay Catch', 'city': 'Chennai', 'neighborhood': 'Besant Nagar',
        'address': '25, Elliot Beach Road, Besant Nagar', 'state': 'Tamil Nadu', 'pincode': '600090',
        'tagline': 'Fresh coastal catch and pepper-fried prawns',
        'description': 'Daily catch seafood cooked in classic coastal Tamil, Konkan, and continental styles at Elliot Beach.',
        'price_range': 'fine', 'cuisines': ['Seafood'],
        'avg_rating': 4.6, 'total_reviews': 245, 'is_featured': False,
        'features': {'has_parking': True, 'has_outdoor_seating': True, 'is_wheelchair_accessible': True, 'has_wifi': True},
        'tables': [
            ('1', 2, 'window', 1, 'A'), ('2', 4, 'window', 1, 'A'),
            ('3', 4, 'outdoor', 1, 'O'), ('4', 6, 'booth', 1, 'B'), ('5', 8, 'private', 2, 'P'),
        ],
    },
    {
        'name': 'Konkan Harbour', 'city': 'Chennai', 'neighborhood': 'Triplicane',
        'address': '88, Kamarajar Salai, Triplicane', 'state': 'Tamil Nadu', 'pincode': '600005',
        'tagline': 'Coastal masala grills and crab ghee roast by Marina',
        'description': 'Refined coastal seafood classics overlooking Marina Beach along Kamarajar Salai.',
        'price_range': 'luxury', 'cuisines': ['Seafood', 'North Indian'],
        'avg_rating': 4.8, 'total_reviews': 270, 'is_featured': True,
        'features': {'has_valet': True, 'has_bar': True, 'has_private_dining': True, 'has_wifi': True},
        'tables': [
            ('1', 2, 'window', 1, 'A'), ('2', 2, 'window', 1, 'A'),
            ('3', 4, 'standard', 1, 'B'), ('4', 6, 'round', 1, 'B'), ('5', 10, 'private', 2, 'P'),
        ],
    },
]


class Command(BaseCommand):
    help = 'Seed sample data'

    def add_arguments(self, parser):
        parser.add_argument('--clear', action='store_true')

    def handle(self, *args, **options):
        if options['clear']:
            from restaurants.models import Restaurant, Table
            from reservations.models import Reservation
            Reservation.objects.all().delete()
            Table.objects.all().delete()
            Restaurant.objects.all().delete()
            self.stdout.write('Cleared existing data.')

        self._cuisines()
        self._admin()
        self._customers()
        self._restaurants()
        self.stdout.write(self.style.SUCCESS(
            '\n✓ Seeded! Admin: admin@tablemaster.in / admin123  |  Customer: priya@example.com / test1234'
        ))

    def _cuisines(self):
        from restaurants.models import CuisineType
        from django.utils.text import slugify
        n = 0
        for name, icon, order in CUISINES:
            _, created = CuisineType.objects.get_or_create(
                name=name, defaults={'slug': slugify(name), 'icon': icon, 'order': order}
            )
            if created: n += 1
        self.stdout.write(f'  Cuisines: {n} new')

    def _admin(self):
        if not User.objects.filter(email='admin@tablemaster.in').exists():
            User.objects.create_superuser(
                username='admin', email='admin@tablemaster.in', password='admin123',
                first_name='Admin', last_name='TableMaster', role='admin',
            )
            self.stdout.write('  Admin created')

    def _customers(self):
        from accounts.models import CustomerProfile
        for d in [
            {'username': 'priya', 'email': 'priya@example.com', 'first_name': 'Priya', 'last_name': 'Sharma'},
            {'username': 'rahul', 'email': 'rahul@example.com', 'first_name': 'Rahul', 'last_name': 'Gupta'},
        ]:
            if not User.objects.filter(email=d['email']).exists():
                u = User.objects.create_user(role='customer', **d, password='test1234')
                CustomerProfile.objects.get_or_create(user=u, defaults={'loyalty_points': random.randint(0, 200)})
        self.stdout.write('  Customers OK')

    def _restaurants(self):
        from restaurants.models import Restaurant, CuisineType, Table, RestaurantHours
        from django.utils.text import slugify
        from datetime import time as t

        owner = User.objects.filter(role='admin').first()
        created_count = 0
        updated_count = 0

        for idx, d in enumerate(RESTAURANTS):
            slug = slugify(d['name'])
            avg_rating = d.get('avg_rating', round(random.uniform(4.2, 4.9), 2))
            defaults = {
                'name': d['name'],
                'owner': owner,
                'tagline': d.get('tagline', ''),
                'description': d['description'],
                'address': d['address'],
                'city': d['city'],
                'neighborhood': d.get('neighborhood', ''),
                'state': d['state'],
                'pincode': d['pincode'],
                'phone': f'+91 9{random.randint(100000000,999999999)}',
                'price_range': d['price_range'],
                'status': 'active',
                'is_featured': d.get('is_featured', False),
                'is_verified': True,
                'avg_rating': avg_rating,
                'total_reviews': d.get('total_reviews', random.randint(40, 320)),
                'food_rating': avg_rating,
                'service_rating': max(4.0, round(avg_rating - 0.1, 2)),
                'ambiance_rating': min(5.0, round(avg_rating + 0.1, 2)),
                'cover_image_url': d.get('cover_image_url', COVER_IMAGES[idx % len(COVER_IMAGES)]),
                'opening_time': t(11, 0),
                'closing_time': t(23, 0),
                **d.get('features', {}),
            }

            rest, created = Restaurant.objects.update_or_create(slug=slug, defaults=defaults)

            for cname in d['cuisines']:
                try:
                    rest.cuisine_types.add(CuisineType.objects.get(name=cname))
                except CuisineType.DoesNotExist:
                    pass

            if not rest.tables.exists():
                for num, cap, ttype, floor, section in d['tables']:
                    Table.objects.create(
                        restaurant=rest, table_number=num, capacity=cap,
                        table_type=ttype, floor=floor, section=section, is_active=True,
                        has_window_view=(ttype == 'window'),
                        is_private=(ttype == 'private'),
                        is_outdoor=(ttype == 'outdoor'),
                        is_round=(ttype == 'round'),
                        is_accessible=(floor == 1 and ttype in ('standard', 'booth')),
                    )

            # Operating hours (integers 0=Mon … 6=Sun)
            for day_int in range(7):
                RestaurantHours.objects.get_or_create(
                    restaurant=rest, day_of_week=day_int,
                    defaults={'open_time': t(11, 0), 'close_time': t(23, 0), 'is_open': True},
                )
            if created:
                created_count += 1
            else:
                updated_count += 1

        self.stdout.write(f'  Restaurants: {created_count} created, {updated_count} updated')
