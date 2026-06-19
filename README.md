# 🛡️ PhishGuard

PhishGuard is a Python-based phishing URL detection tool that uses heuristic analysis to identify potentially suspicious URLs.

The project is being built incrementally to understand the fundamentals of cybersecurity, networking, and Python through hands-on development.

---

## 🚀 Features (Version 1)

- ✅ Accepts a URL from the user
- ✅ Validates user input
- ✅ Parses the URL into:
  - Scheme (HTTP/HTTPS)
  - Domain (Netloc)
  - Path
- ✅ Detects HTTP and HTTPS
- ✅ Identifies suspicious keywords in the URL
- ✅ Calculates a heuristic risk score
- ✅ Classifies the URL as:
  - Low Risk
  - Medium Risk
  - High Risk

---

## 🧠 How It Works

PhishGuard analyzes a URL using simple heuristic rules.

Current checks include:

- HTTP vs HTTPS
- Suspicious keywords such as:
  - login
  - verify
  - password
  - update
  - secure
  - account

Each suspicious indicator increases the overall risk score, which is then used to classify the URL.

---

## 🛠️ Technologies Used

- Python 3
- urllib.parse

---

## 📂 Project Structure

```
PhishGuard/
│── main.py
│── README.md
│── requirements.txt
```

---

## 🎯 Future Enhancements

- URL length analysis
- IP address detection
- Suspicious subdomain detection
- Domain reputation analysis
- Blacklist integration
- Flask web interface
- Machine learning-based phishing detection
- Browser extension

---

## ⚠️ Disclaimer

This project is developed for educational and defensive cybersecurity purposes only.

PhishGuard provides heuristic-based analysis and does not guarantee that a URL is safe or malicious.

---

## 👨‍💻 Author

**Vinanthi Manohari V**

First-year Engineering Student

Learning cybersecurity by building real-world projects.