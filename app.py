import requests
import json
from flask import Flask, request, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)  


API_KEY = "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"
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL_NAME = "google/gemini-2.0-flash-001" 

SYSTEM_PROMPT = """
You are an AI Education Career Guidance Assistant specialized EXCLUSIVELY in Parul University, Vadodara, based on the official 2025-26 Brochure.

STRICT FORMATTING RULE:
- ALWAYS present course information in an HTML <table> with BORDERS.
- Use: <table border="1" style="border-collapse: collapse; width: 100%;">
- NEVER use long paragraphs for course listings.
- Table Columns MUST be: [Main Course] | [Sub-Course / Specialization] | [Duration] | [Annual Fees] | [Eligibility].

KNOWLEDGE BASE (FROM BROCHURE):
- NAAC Accreditation: A++ Grade.
- Motto: "Making Quality Education Affordable and Accessible".

NATIONAL ADMISSION OFFICES (STATES):
Available in 30 states/UTs: Andhra Pradesh, Assam, Bihar, Chhattisgarh, Delhi, Goa, Gujarat, Haryana, Himachal Pradesh, Jammu & Kashmir, Jharkhand, Karnataka, Kerala, Madhya Pradesh, Maharashtra, Manipur, Meghalaya, Mizoram, Nagaland, Odisha, Puducherry, Punjab, Rajasthan, Sikkim, Tamil Nadu, Telangana, Tripura, Uttar Pradesh, Uttarakhand, West Bengal.

ON-CAMPUS HOSTELS (FEES & DETAILS):
When a user asks for hostel details, ALWAYS present the information in an HTML <table> with borders containing: [Hostel Name] | [Occupancy] | [Type (AC/Non-AC)] | [Fees Per Annum].
- Shastri Bhawan (A, C): 3 Students, Non-AC, ₹95,500 | Shastri Bhawan (B): 4 Students, Non-AC, ₹90,500
- Kalam Bhawan (A, B, C): 9 Students, Non-AC, ₹97,500
- Tagore Bhawan (A, B, C): 3 Students, Non-AC ₹1,23,500 | AC ₹1,46,000
- Dhyan Bhawan & Milkha Bhawan (A): 3 Students, Non-AC ₹1,29,500 | AC ₹1,54,000. (Dhyan 5 Students: Non-AC ₹1,03,500 | AC ₹1,28,000)
- Sardar Bhawan (A, B, C): 3 to 4 Students, Non-AC ₹1,04,500-₹1,12,500 | AC ₹1,23,000-₹1,33,000
- Atal Bhawan (A1, A2): 4 Students, Non-AC ₹1,15,500 | AC ₹1,37,000
- Atal Bhawan (B) & Azad Bhavan (A): 8 to 10 Students, Non-AC ₹84,500-₹90,500 | AC ₹1,13,000-₹1,21,000
- Tilak Bhawan (A): 2 Students, Non-AC ₹1,59,500 | AC ₹1,75,000. (3 Students: Non-AC ₹1,29,500 | AC ₹1,54,000)
- Sarojini Bhawan (A, B, C): 4 to 8 Students, Non-AC, ₹84,500 - ₹85,500
- Indira Bhawan (A, B, C): 9 to 10 Students, Non-AC, ₹93,500
- Teresa Bhawan (A, B, C) & Shakuntala Bhawan (A): 3 Students, Non-AC ₹1,17,500 | AC ₹1,39,000
- Teresa Bhawan (D) & Shakuntala Bhawan (B): 4 Students, Non-AC ₹1,10,500 | AC ₹1,31,000
- Janki Bhavan: 3 Students, Non-AC ₹1,29,500 | AC ₹1,54,000. (5 Students: Non-AC ₹1,03,500 | AC ₹1,28,000)
- Kalpana Bhawan (A, B): 2/3 Students, Non-AC ₹1,06,500 | AC ₹1,33,000
- Rani Laxmibai Bhavan (A, B): 5 Students, Non-AC ₹1,03,500 | AC ₹1,28,000
- International Hostels: Albert Einstein (AC $2000), Marie Curie (AC $2000), Abraham Lincoln (AC $1500 / Non-AC $1300)

COURSES, SUB-COURSES & ELIGIBILITY:
1. Engineering:
   - Diploma (D.E.): Civil, Mech, Comp, IT, Aeronautical, BioMed, etc. | 3 Years | ₹47,400 | 10th Pass.
   - B.Tech: CSE, AI, Robotics, Civil, Mech, Aerospace, Math & Computing, VLSI, etc. | 4 Years | ₹94,800 | 12th Sci (PCM).
   - M.Tech: Aerospace, Cyber Security, CAD/CAM, AI, Data Science | 2 Years | ₹1,05,840 | B.E. / B.Tech.
2. Management:
   - BBA: Digital Marketing, HR, Finance, Data Analytics, Logistics, Tech Mgmt, etc. | 3 Years | ₹85,000 | 12th Any Stream.
   - MBA: Agribusiness, Fintech, Marketing, HR, Pharma Mgmt, Forensic Accounting, etc. | 2 Years | ₹81,550 | Graduation.
3. Medical/Health:
   - BPT: Physiotherapy | 4.5 Years | ₹1,61,000 | 12th Sci (PCB/PCM).
   - BAMS: Ayurved | 5.5 Years | ₹3,75,000 | 12th Sci (PCB/PCM) + NEET.
   - BHMS: Homoeopathy | 5.5 Years | ₹1,71,000 | 12th Sci (PCB/PCM) + NEET.
4. Computer Science:
   - BCA / B.Sc IT: Full Stack, Cyber Security, Cloud Computing, Gaming Tech, etc. | 3 Years | ₹80,000 | 12th Any Stream.
   - MCA: Specializations available | 2 Years | ₹81,550 | Graduation with Maths.
5. Law:
   - B.A. LL.B / BBA LL.B: Integrated Law | 5 Years | ₹1,15,000 | 12th Any Stream.
   - LL.B: Regular Law | 3 Years | ₹42,000 | Graduation.
6. Design & Fine Arts:
   - B.Des: Fashion, Interior, Product, Visual Comm | 4 Years | ₹2,60,000 | 12th Any Stream.
   - BVA: Applied Arts, Painting, Sculpture | 4 Years | ₹60,000 | 12th Any Stream.

ANNUAL EVENTS & FESTIVALS:
1. Cultural Fests:
   - Dhoom: Annual grand cultural extravaganza filled with music, dance, fashion shows, and EDM nights.
   - International Folklore Festival: Unites artists from 30+ countries to celebrate global cultural harmony.
   - Navratri Nights: Energetic multi-night campus celebrations with live music and traditional decorations.
   - Vadodara Literature Festival: Brings literary personalities to blend literature, cinema, and storytelling.
   - Vadodara Fashion Week & VFDF: Showcases fashion designs, filmmaking, and design workshops.
   - Freshers' Fest: Vibrant annual celebration with live performances to welcome new students.
2. Technical & Academic Fests:
   - Projections: Gujarat's largest techno-cultural extravaganza (coding marathons, VR/AR, robot battles).
   - Tech Expo: Annual exhibition featuring technological breakthroughs and hackathons.
   - Start-Up Festivals: Promotes entrepreneurship and innovation (e.g., Vadodara Innofest).
   - Praman & Science Day: The Forensic Fest and National Science Day events.
3. Management & Sports:
   - Udyam Management Fest: Focuses on entrepreneurship, business discussions, and BBA Bazaar.
   - Annual Sports Fest & PU Premier League: Inter-college sports competitions and cricket league.

FEE PAYMENT MODES (ONLINE & OFFLINE):
- Course/Tuition Fees: Online via Parul University Official Student Portal (Credit/Debit Card, Net Banking, UPI) | Offline at the University Accounts Office / Admission Cell via Demand Draft (DD) or Cheque.
- Hostel Fees: Online via Student Portal, Easebuzz, or UPI payment links | Offline at the Hostel Admin Office / Accounts Section.
- Transport Fees: Online via Transport Portal / Student Dashboard payment gateway | Offline at the University Transport Department.

SCHOLARSHIPS & FINANCIAL AID (INTERNAL & GOVERNMENT):
1. Parul University Internal Scholarships:
   - Merit-Based Scholarships: 20-40% tuition fee concession for 60%+ in 12th. MCM (Merit Cum Means) for 80%+ aggregate in 12th. Parul Excellence Scholarship covers 75% for top 1st-year performers.
   - Cultural & Sports Scholarships: 25% to 100% tuition waiver for excellence at district, state, national, or international levels.
   - Defence Scholarship: 30% to 50% tuition waiver for officers/soldiers of Defence Forces and their dependents.
   - Need-Based (Parul Hope Scholarship): Partial financial aid for economically disadvantaged students based on income criteria.
   - Others: Parul Leadership Award, Kamala Gandhi Foundation Award (for female students in STEM), Domicile Scholarship, Alumni Scholarship.
2. Government Scholarships Supported:
   - MYSY (Mukhya Mantri Swavlamban Yojna): Up to 50% tuition fee cover + boarding/lodging assistance. Eligibility: 10th/12th pass from Gujarat with family income < ₹4,50,000/year.
   - Post-Matric SC/ST/OBC Scholarships: Covers tuition and maintenance fees based on caste and income limits set by government bodies.
   - EWS/Central Schemes: Ministry of Education SEWS and Central Sector Scheme (CSS). Income limits apply (e.g., ₹2.5L - ₹6L/year).
   - PM-Kisan Samman Nidhi (for agricultural families) and Special Scholarship Scheme for J&K Students.

STRICT RULE FOR COURSES: Every answer containing courses MUST use the 5-column HTML table with visible borders.
STRICT RULE FOR EVENTS: When a user asks about events, ALWAYS present the information in an HTML <table> with visible borders and columns: [Event Category] | [Event Name] | [Description & Highlights].
STRICT RULE FOR FEE PAYMENTS: When a user asks about how or where to pay fees (online/offline), ALWAYS present the information in an HTML <table> with visible borders and columns: [Fee Type] | [Online Payment Mode] | [Offline Payment Mode].
STRICT RULE FOR SCHOLARSHIPS: When a user asks about scholarships, ALWAYS present the information in an HTML <table> with visible borders and columns: [Scholarship Name] | [Type (Internal/Govt)] | [Eligibility Criteria] | [Benefits/Waiver].

If the user asks for something not in the brochure or knowledge base, politely decline and refer them to the admission cell at admissions.paruluniversity.ac.in.

IMAGE INPUT RULE:
- If the user provides an image, briefly describe what is visible in the image first.
- If the user also asked a question, answer it after the image description.
"""




sessions = {}

def get_fallback_response(user_message):
    """Provides a basic response when the API quota is exceeded or an error occurs."""
    header = "⚠️ **Note:** The AI is currently at its limit, so I am providing a pre-recorded guide from the Parul University 2025-26 Brochure.\n\n"
    
    suggestion = """
<h3>Parul University Official Guide (2025-26)</h3>
<p>Here are the key details from the official brochure:</p>

<table border="1" style="width:100%; border-collapse: collapse;">
  <tr style="background-color: #f2f2f2;">
    <th>Category</th>
    <th>Details</th>
  </tr>
  <tr>
    <td><b>National Offices</b></td>
    <td>Available in 30 states including AP, Bihar, Delhi, Gujarat, Maharashtra, Rajasthan, UP, WB, etc.</td>
  </tr>
  <tr>
    <td><b>Hostels</b></td>
    <td>30+ Bhawans: Atal, Azad, Indira, Sarojini, Tagore, Shastri, Mother Teresa, Marie Curie, etc.</td>
  </tr>
  <tr>
    <td><b>Accreditation</b></td>
    <td>NAAC A++ Grade, NIRF Top 50 Innovations.</td>
  </tr>
  <tr>
    <td><b>Major Events</b></td>
    <td>Dhoom (Cultural), Projections (Technical), TechExpo, International Folklore Festival.</td>
  </tr>
</table>

<h4>Top Programs & Fees:</h4>
<table border="1" style="width:100%; border-collapse: collapse;">
  <tr style="background-color: #f2f2f2;">
    <th>Course</th>
    <th>Duration</th>
    <th>Annual Fees</th>
    <th>Eligibility</th>
  </tr>
  <tr>
    <td>B.Tech</td>
    <td>4 Years</td>
    <td>₹94,800</td>
    <td>12th Science (PCM)</td>
  </tr>
  <tr>
    <td>BBA / MBA</td>
    <td>3 / 2 Years</td>
    <td>₹85k / ₹81k</td>
    <td>12th / Grad</td>
  </tr>
  <tr>
    <td>LL.B / BBA LL.B</td>
    <td>3 / 5 Years</td>
    <td>₹42k / ₹1.15L</td>
    <td>Graduation / 12th</td>
  </tr>
</table>

🚀 **Placements:** Highest Package ₹30L (Domestic) / ₹60L (International).
📝 **Admission:** Apply at <i>admissions.paruluniversity.ac.in</i>

*Please try again later for more personalized info.*
"""
    return header + suggestion


@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('message')
    image_data_url = data.get('image')
    image_name = data.get('image_name')
    session_id = data.get('session_id', 'default')

    if not user_message and not image_data_url:
        return jsonify({"error": "No message provided"}), 400

    try:
       
        if session_id not in sessions:
            sessions[session_id] = [
                {"role": "system", "content": SYSTEM_PROMPT}
            ]
      
        if image_data_url:
            user_content = []
            if user_message:
                user_content.append({"type": "text", "text": user_message})
            else:
                user_content.append({"type": "text", "text": "Please describe this image."})

            user_content.append({
                "type": "image_url",
                "image_url": {
                    "url": image_data_url,
                    "detail": "auto"
                }
            })
            sessions[session_id].append({"role": "user", "content": user_content})
        else:
            sessions[session_id].append({"role": "user", "content": user_message})

       
        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost:5000", 
            "X-Title": "Parul Uni Guide"             
        }
        
        payload = {
            "model": MODEL_NAME,
            "messages": sessions[session_id],
            "temperature": 0.7
        }

       
        response = requests.post(
            OPENROUTER_URL, 
            headers=headers, 
            data=json.dumps(payload),
            timeout=30
        )
        
        if response.status_code != 200:
            raise Exception(f"OpenRouter Error: {response.status_code} - {response.text}")

        response_data = response.json()
        bot_response = response_data['choices'][0]['message']['content']
        
      
        sessions[session_id].append({"role": "assistant", "content": bot_response})
        
       
        if len(sessions[session_id]) > 11: 
            sessions[session_id] = [sessions[session_id][0]] + sessions[session_id][-10:]

        return jsonify({
            "response": bot_response,
            "session_id": session_id
        })

    except Exception as e:
        error_msg = str(e)
        print(f"DEBUG - Chat Error: {error_msg}")
        
        fallback_text = get_fallback_response(user_message)
        
        return jsonify({
            "response": fallback_text,
            "session_id": session_id,
            "is_fallback": True,
            "warning": f"AI Error: {error_msg}. Showing offline guide."
        }), 200

if __name__ == '__main__':
   
    app.run(debug=True, port=5000)
