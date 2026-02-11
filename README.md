# PhishGuard – Intelligent Phishing Detection System

PhishGuard is a **web-based cybersecurity prototype** designed to detect and classify suspicious URLs in real time.
It helps users identify potential phishing threats before sharing sensitive information, improving **digital safety and awareness**.

---

## Problem Statement

Phishing attacks are among the most common cyber threats, where fake websites or links trick users into revealing passwords, banking details, or personal data.
Students, beginners, and non-technical users often struggle to distinguish between **legitimate and malicious links**, leading to financial loss and privacy breaches.

PhishGuard addresses this issue by providing a **simple, fast, and explainable phishing detection system**.

---

## Proposed Solution

PhishGuard analyzes suspicious URLs using **rule-based security checks** such as:

* HTTPS availability
* Suspicious keywords in the URL
* Abnormal URL length
* Irregular domain structure

Based on these indicators, the system generates a **risk score** and classifies the URL as:

* **Safe**
* **Suspicious**
* **Phishing**

It also provides **clear reasoning** to help users understand why a link may be dangerous.

---

## Features

* Real-time phishing detection
* Explainable security analysis
* Lightweight and fast processing
* Clean and user-friendly web interface
* Hackathon-ready prototype architecture

---

## Tech Stack

**Frontend**

* HTML
* CSS
* JavaScript

**Backend**

* Python
* Flask

**Detection Method**

* Rule-based logic
* Keyword analysis
* URL structure validation

---

## Project Structure

```
phishguard/
│
├── app.py
├── requirements.txt
└── templates/
    └── index.html
```

---

## Installation & Setup

### 1. Clone the repository

```
git clone <your-repo-link>
cd phishguard
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Run the application

```
python app.py
```

### 4. Open in browser

```
http://127.0.0.1:5000
```

---

## Demo Test URLs

**Safe**

```
https://google.com
```

**Suspicious**

```
http://example-login.com
```

**Phishing**

```
http://paypal-secure-login-free-offer.xyz
```

---

## Future Scope

* Machine learning-based phishing detection
* Browser extension for real-time protection
* Email scanning integration
* Organization-level cybersecurity dashboard

