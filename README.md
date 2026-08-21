# ShaktiVOX – Smart Women Safety System

ShaktiVOX is a smart women's safety system built to make emergency response faster, safer, and more accountable. It combines discreet emergency activation, real-time alerting, AI-based risk prediction, and public accountability into one connected platform.

---

## 🚨 Problem It Solves

- **Delayed or unsafe emergency activation** — Most safety apps require an obvious "panic button," which can alert an attacker and put the user at greater risk.
- **Lack of real-time visibility for trusted contacts** — Static SOS alerts don't let family/friends track a live situation.
- **Insufficient evidence for reporting** — Victims often lack documented proof for police or legal follow-up.
- **No proactive risk awareness** — Most systems are reactive, not preventive.
- **Lack of accountability in case handling** — Filed cases often see no visible follow-up, leaving victims and families in the dark.

---

## ✅ Key Features

- **Disguised Calculator Interface** — SOS can be triggered discreetly through a calculator UI, without alerting anyone nearby.
- **Live Location Sharing** — Real-time location shared with emergency contacts during an SOS event.
- **Multi-Channel Alerts** — SMS and voice call alerts via Twilio, plus email notifications, ensuring contacts are reached even if one channel fails.
- **Evidence Capture** — Automatic photo/audio recording during an SOS trigger for future reporting or legal use.
- **AI-Based Risk Prediction** — A Logistic Regression model trained on crime-related data (NCRB + Chicago crime datasets) predicts area-wise safety risk, helping users make informed decisions before entering a location.
- **Public Accountability Dashboard** — A dashboard integrated with police case data, showing case counts, filing dates, and status/action taken — enabling public and NGO visibility if a case is delayed or mishandled.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Flask (Python) |
| Database | MySQL |
| Frontend | HTML, CSS, JavaScript |
| APIs | REST APIs, Twilio (SMS/Voice) |
| Machine Learning | Scikit-learn (Logistic Regression), Pandas, NumPy |
| Version Control | Git & GitHub |

---

## 📂 Project Structure

```
ShaktiVOX/
├── backend/
│   ├── app.py                  # Main Flask application
│   ├── database.py             # Database connection & queries
│   ├── utils.py                # Helper utilities
│   ├── ai/                     # ML model training & prediction scripts
│   ├── routes/                 # API route handlers (SOS, register, report, upload)
│   └── escalation/             # Escalation logic for delayed responses
├── frontend/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── sos.html
│   ├── report.html
│   ├── dashboard.html
│   ├── map.html
│   ├── script.js
│   └── style.css
├── shaktivox_ml/                # ML notebooks and experiments
├── dataset/                     # Crime datasets (excluded from repo — see below)
├── requirements.txt
└── README.md
```

---

## 📊 Dataset Note

The full crime datasets (NCRB data, Chicago crime dataset, and harassment-type datasets) used to train the risk-prediction model are **not included in this repository** due to GitHub's file size limits. 

To run the ML component locally, place the following datasets inside a `dataset/` folder:
- NCRB crime data (`ncrb.csv`)
- Chicago crime dataset (`chicago.csv`)
- Harassment-category datasets (`commenting`, `groping`, `ogling` — train/test/dev splits)

---

## ⚙️ Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/Riyakumari2005/ShaktiVOX---Voice-Of-Women.git
   cd ShaktiVOX---Voice-Of-Women
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**

   Create a `.env` file in the root directory with your own credentials:
   ```
   TWILIO_ACCOUNT_SID=your_account_sid
   TWILIO_AUTH_TOKEN=your_auth_token
   DB_HOST=your_db_host
   DB_USER=your_db_user
   DB_PASSWORD=your_db_password
   DB_NAME=your_db_name
   ```

4. **Set up the database**
   - Create a MySQL database and configure the connection in `backend/database.py`.

5. **Run the Flask backend**
   ```bash
   python backend/app.py
   ```

6. **Open the frontend**
   - Open `frontend/index.html` in your browser, or serve it through the Flask app.

---

## 🚧 Current Status

**Working:**
- SOS trigger with disguised calculator UI
- SMS/voice/email alerting
- Photo/audio evidence capture
- Logistic Regression-based risk prediction model
- Basic dashboard UI

**In Progress / Planned:**
- Full integration of the public police-accountability dashboard with live police case data
- Enhanced risk model accuracy with expanded datasets
- Deployment to a live hosting environment

---

## 👩‍💻 Author

**Riya Kumari**
B.Tech, Computer Science and Engineering — Noida Institute of Engineering and Technology
📧 riyakumari10438@gmail.com | 🔗 [LinkedIn](https://linkedin.com/in/riya-kumar06) | 💻 [GitHub](https://github.com/RiyaKumari2005)

---

## 📄 License

This project was built for educational and social-impact purposes as part of academic and hackathon work.
