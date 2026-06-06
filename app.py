from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import re
import random

app = Flask(__name__)
CORS(app)

# Dictionary containing 5 variations for every response category
RESPONSES = {
    'greetings': [
        "Hi there.",
        "Hello.",
        "Welcome to Majungu Security.",
        "Good day.",
        "Greetings."
    ],
    'farewells': [
        "Goodbye. Let us know if you need anything else.",
        "Take care. We are here if you have more questions.",
        "Have a great day.",
        "Goodbye for now.",
        "Thank you for reaching out. Have a good one."
    ],
    'appreciation': [
        "You're very welcome.",
        "No problem at all.",
        "Glad to help.",
        "Anytime.",
        "It's our pleasure."
    ],
    'apologies': [
        "No worries at all.",
        "That is completely fine.",
        "No need to apologize.",
        "It's all good.",
        "Not a problem."
    ],
    'services': [
        "We handle Razor wire, Electric fence, CCTV cameras, Gate motors, and Farm wire installations.",
        "Our team specializes in CCTV, electric fencing, razor wire, gate motors, and farm wire.",
        "We offer installation for security systems including CCTV, electric fences, gate motors, and wire fencing.",
        "We provide comprehensive security installations: CCTV, gate motors, and various fencing (electric, razor, farm).",
        "Our services include installing gate motors, CCTV cameras, razor wire, farm wire, and electric fences."
    ],
    'price_razor': [
        "Razor wire is K300 per 10m roll.",
        "For razor wire, the cost is K300 for a 10-meter roll.",
        "A 10m roll of razor wire costs K300.",
        "We charge K300 per 10m roll for razor wire.",
        "Razor wire pricing is set at K300 for every 10m roll."
    ],
    'price_motor': [
        "The Gate motor D6 smart is K13,000.",
        "Our D6 smart gate motor costs K13,000.",
        "For a D6 smart gate motor, the price is K13,000.",
        "The D6 smart motor is available for K13,000.",
        "We install the D6 smart gate motor for K13,000."
    ],
    'price_general': [
        "Pricing varies by the system you need. Are you looking for gate motor or razor wire prices?",
        "Costs depend on the specific installation. What service are you interested in?",
        "We have different rates for fencing and motors. Which product do you need priced?",
        "To give you an accurate cost, let me know if you need prices for CCTV, fencing, or motors.",
        "Prices differ based on the service. Can you specify what you want installed?"
    ],
    'contact': [
        "You can call us on 0973551272 or 0972434323, or email mahekeyamajungu@gmail.com.",
        "Reach us directly at 0973551272 or 0972434323. Our email is mahekeyamajungu@gmail.com.",
        "Give us a call at 0973551272 / 0972434323.",
        "Our contact numbers are 0973551272 and 0972434323.",
        "Feel free to call 0973551272 or email us at mahekeyamajungu@gmail.com."
    ],
    'website': [
        "View our full portfolio here: majungusecuritysystems.netlify.app",
        "Check out our website at majungusecuritysystems.netlify.app",
        "You can find more details online: majungusecuritysystems.netlify.app",
        "Visit our site: majungusecuritysystems.netlify.app",
        "All our details are on our website: majungusecuritysystems.netlify.app"
    ],
    'buy_intent': [
        "I can connect you to our team to arrange the installation. Please message them on WhatsApp here: https://wa.me/260973551272",
        "Let's get that set up for you. Chat directly with our installation team on WhatsApp: https://wa.me/260973551272",
        "To proceed with an order or installation, please reach out on WhatsApp: https://wa.me/260973551272",
        "Our technicians handle all bookings directly. Connect with them here: https://wa.me/260973551272",
        "Perfect. To finalize your request, please drop a message to our WhatsApp team: https://wa.me/260973551272"
    ],
    'fallback': [
        "I am not entirely sure about that specific detail, but our team can help you on WhatsApp: https://wa.me/260973551272",
        "For complex queries, it is best to speak with our experts directly on WhatsApp: https://wa.me/260973551272",
        "I don't have that information right now. Please message our main line on WhatsApp: https://wa.me/260973551272",
        "Our technical team can answer that for you. Chat with them here: https://wa.me/260973551272",
        "To give you the most accurate answer, let me connect you to our team on WhatsApp: https://wa.me/260973551272"
    ]
}

def get_reply(category):
    return random.choice(RESPONSES[category])

@app.route('/')
def home():
    return render_template('chat.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.get_json() or {}
    user_message = data.get('message', '').lower().strip()
    
    response_parts = []
    
    # 1. Check for Greetings/Pleasantries first (can be combined with other answers)
    if re.search(r'\b(hi|hello|hey|morning|afternoon|evening)\b', user_message):
        response_parts.append(get_reply('greetings'))
    if re.search(r'\b(thanks|thank you|appreciate)\b', user_message):
        response_parts.append(get_reply('appreciation'))
    if re.search(r'\b(sorry|my bad|apologize)\b', user_message):
        response_parts.append(get_reply('apologies'))
        
    # 2. Check for Buying/Booking Intent (Priority overrides general queries)
    intent_handled = False
    if re.search(r'\b(buy|purchase|install|ready|quote|book|order|get started|want to)\b', user_message):
        response_parts.append(get_reply('buy_intent'))
        intent_handled = True
        
    # 3. Process Information Queries if no buy intent was detected
    if not intent_handled:
        if re.search(r'\b(razor wire)\b', user_message):
            if re.search(r'\b(price|cost|how much|charge)\b', user_message):
                response_parts.append(get_reply('price_razor'))
            else:
                response_parts.append(get_reply('price_razor')) # Assume price interest if mentioned
                
        elif re.search(r'\b(gate motor|motor|d6)\b', user_message):
            response_parts.append(get_reply('price_motor'))
            
        elif re.search(r'\b(price|cost|how much|charge)\b', user_message):
            response_parts.append(get_reply('price_general'))
            
        elif re.search(r'\b(service|services|offer|what do you do|help)\b', user_message):
            response_parts.append(get_reply('services'))
            
        elif re.search(r'\b(contact|number|phone|call|email)\b', user_message):
            response_parts.append(get_reply('contact'))
            
        elif re.search(r'\b(website|link|online)\b', user_message):
            response_parts.append(get_reply('website'))
            
        elif re.search(r'\b(bye|goodbye|later|see you)\b', user_message):
            response_parts.append(get_reply('farewells'))
            
    # 4. Fallback if the bot understood absolutely nothing
    if not response_parts:
        response_parts.append(get_reply('fallback'))
        
    # Combine the parts into a single natural paragraph
    final_reply = " ".join(response_parts)

    return jsonify({"reply": final_reply})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5050, debug=True)

