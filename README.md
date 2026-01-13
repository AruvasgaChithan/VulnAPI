## 🔐 VulnAPI — OWASP API Security Lab
<img width="1024" height="374" alt="VulnAPI" src="https://github.com/user-attachments/assets/bc732a66-848a-44e8-83c8-000c1a8ccc3d" />


VulnAPI is a deliberately vulnerable OWASP API Top 10 security lab designed to help security researchers and bug bounty hunters practice real-world API exploitation.

• No Swagger
• No API documentation
• No auto-discovery

• Manual endpoint discovery
• Parameter fuzzing
• Realistic bug bounty workflow

## What You’ll Learn

-Manual API endpoint discovery

-Parameter identification without documentation

-Exploiting OWASP API Top 10 vulnerabilities

-Using Burp Suite + Browser DevTools effectively / postman

-Thinking like a real attacker

## Covered Vulnerabilities

API1: Broken Object Level Authorization

API2: Broken Authentication

API3: Mass Assignment

API4: Unrestricted Resource Consumption

API5: Broken Function Level Authorization

API6: Business Logic Flaws

API7: Server-Side Request Forgery (SSRF)

API8: Security Misconfiguration

API9: Improper Inventory Management

API10: Unsafe Consumption of APIs

## 🛠 Tech Stack

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge\&logo=python\&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-API-black?style=for-the-badge\&logo=flask)
![HTML5](https://img.shields.io/badge/HTML5-Markup-E34F26?style=for-the-badge\&logo=html5\&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-Styling-1572B6?style=for-the-badge\&logo=css3\&logoColor=white)
![Jinja](https://img.shields.io/badge/Jinja2-Templates-B41717?style=for-the-badge)
![Burp Suite](https://img.shields.io/badge/Burp_Suite-Security_Testing-FF6633?style=for-the-badge)
![OWASP](https://img.shields.io/badge/OWASP-API_Top_10-000000?style=for-the-badge\&logo=owasp)
![Git](https://img.shields.io/badge/Git-Version_Control-F05032?style=for-the-badge\&logo=git\&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-Test_Environment-FCC624?style=for-the-badge\&logo=linux\&logoColor=black)
![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?style=for-the-badge&logo=docker&logoColor=white)


## Quick Start (Docker – Recommended)
Prerequisites

**Clone the Repository**
```bash
git clone https://github.com/<your-username>/VulnAPI.git
```
**Navigate into the Project**
```bash
cd VulnAPI
```
**Docker installed**

Docker service running

**Build the Image**
```bash
docker build -t vulnapi .
```
**Run the Lab**
```bash
docker run -d -p 5000:5000 --name vulnapi vulnapi
```
**Access the Lab**

Open in browser:
```bash
http://127.0.0.1:5000
```

To stop and remove:

docker stop vulnapi
docker rm vulnapi

## 🎯 Lab Focus

![API Security](https://img.shields.io/badge/API_Security-Hands--On-red?style=for-the-badge)
![Bug Bounty](https://img.shields.io/badge/Bug_Bounty-Real_World-blue?style=for-the-badge)
![CTF](https://img.shields.io/badge/CTF-Like_Challenges-purple?style=for-the-badge)
![No Swagger](https://img.shields.io/badge/No_Swagger-No_Docs-critical?style=for-the-badge)

## ⚠️ Disclaimer

This project is intentionally vulnerable.

Run only in local or isolated environments

Do NOT expose to the public internet

For educational and ethical testing only

## 👨‍💻 Author

**Aruvasaga Chithan**

Cybersecurity • API Security • Bug Bounty • CTFs

## 🔗 Connect with Me
<p align="left"> <a href="https://www.linkedin.com/in/<your-linkedin-username>/" target="_blank"> <img src="https://img.shields.io/badge/LinkedIn-View_Profile-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" /> </a> <a href="https://medium.com/@<your-medium-username>" target="_blank"> <img src="https://img.shields.io/badge/Medium-Read_Articles-000000?style=for-the-badge&logo=medium&logoColor=white" /> </a> </p>

⭐ If you enjoy realistic security labs — give it a star.
Think like an attacker. Hack ethically.

