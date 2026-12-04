<!-- ╔══════════════════ HEADER ══════════════════╗ -->
<div align="center">
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="280" height="280" viewBox="0 0 280 280">
  <defs>
    <clipPath id="circle"><circle cx="140" cy="140" r="100"/></clipPath>
    <linearGradient id="ring" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#00FF9C"/>
      <stop offset="100%" stop-color="#2F81F7"/>
    </linearGradient>
    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="4" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>

  <style>
    .spin     { transform-origin: 140px 140px; animation: spin 8s linear infinite; }
    .spin-rev { transform-origin: 140px 140px; animation: spin 14s linear infinite reverse; }
    .pulse    { transform-origin: 140px 140px; animation: pulse 2.4s ease-in-out infinite; }
    @keyframes spin  { to { transform: rotate(360deg); } }
    @keyframes pulse { 0%,100% { opacity: .35; transform: scale(1); }
                       50%     { opacity: .95; transform: scale(1.04); } }
  </style>

  <!-- pulsing glow ring -->
  <circle class="pulse" cx="140" cy="140" r="112" fill="none" stroke="#00FF9C" stroke-width="2" filter="url(#glow)"/>
  <!-- spinning gradient ring -->
  <circle class="spin" cx="140" cy="140" r="122" fill="none" stroke="url(#ring)" stroke-width="4" stroke-dasharray="60 24" stroke-linecap="round"/>
  <!-- counter-spinning dotted ring -->
  <circle class="spin-rev" cx="140" cy="140" r="132" fill="none" stroke="#00FF9C" stroke-opacity=".5" stroke-width="1.5" stroke-dasharray="4 10"/>

  <!-- photo -->
  <circle cx="140" cy="140" r="104" fill="#0D1117"/>
  <image x="40" y="40" width="200" height="200" preserveAspectRatio="xMidYMid slice" clip-path="url(#circle)"
         href="data:image/jpeg;base64,PASTE_BASE64_HERE"
         xlink:href="data:image/jpeg;base64,PASTE_BASE64_HERE"/>

  <!-- orbiting signal dot -->
  <g class="spin"><circle cx="140" cy="18" r="6" fill="#00FF9C" filter="url(#glow)"/></g>
</svg>
<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:0D1117,50:0B3D2E,100:00FF9C&height=240&section=header&text=Sumit%20Kumar&fontSize=66&fontColor=ffffff&animation=fadeIn&fontAlignY=36&desc=From%20magnetic-field%20signals%20to%20microservices&descAlignY=56&descSize=19&descColor=C9D1D9"/>

<h3>Hey there <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Hand%20gestures/Waving%20Hand.png" width="32"/> I'm Sumit, a Backend Engineer who ships for real users</h3>

<!-- Boot-sequence terminal animation -->
<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=18&duration=2200&pause=700&color=00FF9C&multiline=true&repeat=true&width=560&height=120&lines=%3E+booting+sumit_kumar.exe...;%3E+loading+Java+%C2%B7+Python+%C2%B7+SQL+%E2%9C%93;%3E+linking+DRDO+%C2%B7+AAI+%C2%B7+NICSI+%E2%9C%93;%3E+status%3A+open+to+SWE+roles+%5BONLINE%5D" alt="boot sequence"/>

<br/>

<a href="https://linkedin.com/in/YOUR_LINKEDIN"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white"/></a>
<a href="#"><img src="https://img.shields.io/badge/Portfolio-0D1117?style=for-the-badge&logo=googlechrome&logoColor=00FF9C"/></a>
<a href="https://leetcode.com/YOUR_LEETCODE"><img src="https://img.shields.io/badge/LeetCode-500%2B_solved-FFA116?style=for-the-badge&logo=leetcode&logoColor=black"/></a>
<a href="mailto:sumitkumar112206@gmail.com"><img src="https://img.shields.io/badge/Gmail-D14836?style=for-the-badge&logo=gmail&logoColor=white"/></a>

<br/>

<img src="https://komarev.com/ghpvc/?username=YOUR_GITHUB_USERNAME&label=Profile%20Views&color=00FF9C&style=flat-square"/>
<img src="https://img.shields.io/github/followers/YOUR_GITHUB_USERNAME?label=Followers&style=flat-square&color=00FF9C"/>

</div>

<img src="https://user-images.githubusercontent.com/74038190/212284100-561aa473-3905-4a80-b561-0d28506553ee.gif" width="100%">

<!-- ╔══════════════════ ABOUT ══════════════════╗ -->
<h2><img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Laptop.png" width="34"/> About Me <sub><code>$ cat SumitKumar.java</code></sub></h2>

<table>
<tr>
<td width="58%" valign="top">

```java
public class SumitKumar implements Engineer {

  String   base      = "Delhi, India 🇮🇳";
  String   degree    = "B.Tech CSE · GGSIPU";
  double   cgpa      = 8.2;
  int      gradYear  = 2027;

  String[] languages = {"Java","Python","SQL",
                        "TypeScript","C++"};
  String[] backend   = {"Spring Boot","FastAPI",
                        "Node.js","Express"};
  String[] data      = {"PostgreSQL","MySQL",
                        "MongoDB","Redis"};
  String[] shippedAt = {"DRDO","AAI","NICSI"};

  boolean  openToWork = true; // 👈 SWE 2027

  String motto() {
    return "Unclear requirement in,"
         + " reliable backend out.";
  }
}
```

</td>
<td width="42%" align="center" valign="middle">

<img src="https://user-images.githubusercontent.com/74038190/212750147-854a394f-fee9-4080-9770-78a4b7ece53f.gif" width="100%"/>

</td>
</tr>
</table>

- 🏛️ Built software for **3 Govt. of India organizations**: DRDO, AAI and NICSI
- ⚙️ Currently a **Software Developer Intern at NICSI** (Spring Boot · React · PostgreSQL)
- 🧩 **500+ LeetCode** problems solved · **Top 10 / 100+ teams** at Hack Arena, IIIT Delhi
- 💬 Ask me about **REST APIs, microservices, ML model serving, DSA**

<!-- ╔══════════════════ IMPACT ══════════════════╗ -->
<h2><img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Travel%20and%20places/High%20Voltage.png" width="34"/> Impact at a Glance <sub><code>$ ./metrics --summary</code></sub></h2>

<div align="center">

<img src="https://img.shields.io/badge/3-Govt._organizations-00FF9C?style=for-the-badge&labelColor=0D1117"/>
<img src="https://img.shields.io/badge/%3C100ms-API_latency-00FF9C?style=for-the-badge&labelColor=0D1117"/>
<img src="https://img.shields.io/badge/R%C2%B2_0.973-fare_model-00FF9C?style=for-the-badge&labelColor=0D1117"/>
<img src="https://img.shields.io/badge/300K%2B-flight_records-00FF9C?style=for-the-badge&labelColor=0D1117"/>
<br/>
<img src="https://img.shields.io/badge/35%25-faster_signal_analysis-00FF9C?style=for-the-badge&labelColor=0D1117"/>
<img src="https://img.shields.io/badge/5-microservices-00FF9C?style=for-the-badge&labelColor=0D1117"/>
<img src="https://img.shields.io/badge/59-pytest_tests-00FF9C?style=for-the-badge&labelColor=0D1117"/>
<img src="https://img.shields.io/badge/500%2B-LeetCode-00FF9C?style=for-the-badge&labelColor=0D1117"/>

</div>

<img src="https://user-images.githubusercontent.com/74038190/212284100-561aa473-3905-4a80-b561-0d28506553ee.gif" width="100%">

<!-- ╔══════════════════ EXPERIENCE ══════════════════╗ -->
<h2><img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Briefcase.png" width="34"/> Experience <sub><code>$ cat experience.log</code></sub></h2>

```mermaid
timeline
    title Where my code has run
    Sep 2025 : DRDO · SSPL : Live FFT signal tool
    Jun 2026 : Airports Authority of India : Airfare prediction API
    Jul 2026 : NICSI : Govt. project monitoring system
```

<table>
<tr>
<td width="90" align="center"><img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Travel%20and%20places/Classical%20Building.png" width="60"/></td>
<td>

**NICSI (National Informatics Centre Services Inc.)** · Software Developer Intern · `Jul 2026 – Present`
- Building a **project monitoring system for government projects**, with role-based access for 4 user groups: PMC, project managers, OAs and finance
- Built **vendor-billing screens & APIs** from stakeholder requirements, covering hold calculations, pending payments and multi-field filters
- Fixed bugs across React and Spring Boot, and documented every feature I handed over

![](https://img.shields.io/badge/Spring_Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white) ![](https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB) ![](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white) ![](https://img.shields.io/badge/RBAC-4_roles-00FF9C?style=flat-square&labelColor=0D1117)

</td>
</tr>
<tr>
<td width="90" align="center"><img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Travel%20and%20places/Airplane.png" width="60"/></td>
<td>

**Airports Authority of India (AAI)** · Software Developer Intern · `Jun 2026 – Jul 2026`
- Trained an **XGBoost** model on **300K+ flight records** across six cities to predict airfares (**R² 0.973**)
- Served it through **FastAPI endpoints under 100 ms**, with data in PostgreSQL and results on a React dashboard

![](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![](https://img.shields.io/badge/XGBoost-EC6B23?style=flat-square) ![](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white) ![](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white) ![](https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB)

</td>
</tr>
<tr>
<td width="90" align="center"><img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Magnet.png" width="60"/></td>
<td>

**DRDO, Solid State Physics Laboratory (SSPL)** · Technical Intern · `Sep 2025 – Oct 2025`
- Built a **Python/PyQt5 desktop tool with live FFT plots** of magnetic-field readings, which cut manual analysis time by **~35%**
- Wrote sensor-data filtering scripts that improved **SNR by 25–30%**, and automated report export so reporting got **~40% faster**

![](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![](https://img.shields.io/badge/PyQt5-41CD52?style=flat-square&logo=qt&logoColor=white) ![](https://img.shields.io/badge/Signal_Processing-FFT-00FF9C?style=flat-square&labelColor=0D1117)

</td>
</tr>
</table>

<img src="https://user-images.githubusercontent.com/74038190/212284100-561aa473-3905-4a80-b561-0d28506553ee.gif" width="100%">

<!-- ╔══════════════════ PROJECTS ══════════════════╗ -->
<h2><img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Travel%20and%20places/Rocket.png" width="34"/> Featured Projects <sub><code>$ ls ./projects</code></sub></h2>

<!-- HireHeaven -->
<a href="#"><img width="100%" src="https://capsule-render.vercel.app/api?type=rounded&color=0:0D1117,100:00FF9C&height=100&section=header&text=HireHeaven&fontSize=38&fontColor=ffffff&fontAlignY=42&desc=Job%20Portal%20%C2%B7%205%20Dockerized%20Microservices&descAlignY=75&descSize=15"/></a>

<div align="center">

![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-339933?style=flat-square&logo=nodedotjs&logoColor=white)
![Express](https://img.shields.io/badge/Express-000000?style=flat-square&logo=express&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Razorpay](https://img.shields.io/badge/Razorpay-0C2451?style=flat-square&logo=razorpay&logoColor=white)

</div>

```diff
+ 5 microservices (auth · user · job · payment · utils), each in its own Docker container
+ Services talk over REST; emails flow through a message queue (Upstash QStash)
+ JWT login with separate roles for job seekers and recruiters
+ Password-reset tokens in Redis that expire after 15 minutes
+ Razorpay subscriptions for premium plans
+ Gemini resume analysis retries with exponential backoff when the API is overloaded
```

<details>
<summary><b>🔍 View system architecture</b></summary>
<br/>

```mermaid
flowchart LR
    C([👤 Client]) --> AUTH[Auth]
    C --> USER[User]
    C --> JOB[Job]
    C --> PAY[Payment]
    C --> UTIL[Utils]
    AUTH --> R[(Redis)]
    AUTH & USER & JOB & PAY --> DB[(PostgreSQL)]
    PAY --> RZ{{Razorpay}}
    UTIL --> Q[[QStash Queue]] --> E([📧 Email])
```

</details>

<p align="center"><a href="#"><b>💻 Code</b></a> · <a href="#"><b>🌐 Live Demo</b></a></p>

<!-- FareLens -->
<a href="#"><img width="100%" src="https://capsule-render.vercel.app/api?type=rounded&color=0:0D1117,100:2F81F7&height=100&section=header&text=FareLens&fontSize=38&fontColor=ffffff&fontAlignY=42&desc=Flight%20Fare%20Prediction%20Platform&descAlignY=75&descSize=15"/></a>

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-EC6B23?style=flat-square)
![pytest](https://img.shields.io/badge/pytest-59_tests-0A9EDC?style=flat-square&logo=pytest&logoColor=white)
![Alembic](https://img.shields.io/badge/Alembic-migrations-6BA81E?style=flat-square)

</div>

```diff
+ Wrote the FastAPI backend for a 4-person team
+ REST APIs for predictions, price history, watchlists and price alerts
+ JWT authentication, rate limiting and Alembic database migrations
+ XGBoost price model wired into the prediction endpoint
+ Scheduled data refreshes with APScheduler
+ 59 pytest tests guarding the API
```

<details>
<summary><b>🔍 View request flow</b></summary>
<br/>

```mermaid
flowchart LR
    C([👤 Client]) -->|JWT + rate limit| API[FastAPI]
    API --> M{{XGBoost Model}}
    API --> DB[(PostgreSQL)]
    S[⏰ APScheduler] -->|refresh fares| DB
    API --> W[Watchlists & Alerts]
```

</details>

<p align="center"><a href="#"><b>💻 Code</b></a> · <a href="#"><b>🌐 Live Demo</b></a></p>

<img src="https://user-images.githubusercontent.com/74038190/212284100-561aa473-3905-4a80-b561-0d28506553ee.gif" width="100%">

<!-- ╔══════════════════ TECH STACK ══════════════════╗ -->
<h2><img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Hammer%20and%20Wrench.png" width="34"/> Tech Arsenal <sub><code>$ ./stack --list</code></sub></h2>

<div align="center">

<b>💻 Languages</b><br/>
<img src="https://skillicons.dev/icons?i=java,py,cpp,c,js,ts,html,css&theme=dark"/><br/><br/>

<b>⚙️ Backend & Frontend</b><br/>
<img src="https://skillicons.dev/icons?i=spring,fastapi,nodejs,express,react,nextjs&theme=dark"/><br/><br/>

<b>🗄️ Databases</b><br/>
<img src="https://skillicons.dev/icons?i=postgres,mysql,mongodb,redis,supabase&theme=dark"/><br/><br/>

<b>🚀 DevOps & Tools</b><br/>
<img src="https://skillicons.dev/icons?i=docker,git,github,postman,linux,vscode&theme=dark"/><br/><br/>

<b>🧠 Core Concepts</b><br/>
<img src="https://img.shields.io/badge/OOP-0D1117?style=flat-square&logoColor=00FF9C"/>
<img src="https://img.shields.io/badge/DSA-0D1117?style=flat-square"/>
<img src="https://img.shields.io/badge/DBMS-0D1117?style=flat-square"/>
<img src="https://img.shields.io/badge/Operating_Systems-0D1117?style=flat-square"/>
<img src="https://img.shields.io/badge/Computer_Networks-0D1117?style=flat-square"/>
<img src="https://img.shields.io/badge/REST_APIs-00FF9C?style=flat-square&labelColor=0D1117"/>
<img src="https://img.shields.io/badge/Microservices-00FF9C?style=flat-square"/>
<img src="https://img.shields.io/badge/JWT_Auth-00FF9C?style=flat-square"/>
<img src="https://img.shields.io/badge/Agile_%C2%B7_SDLC-00FF9C?style=flat-square"/>

</div>

<!-- ╔══════════════════ PRINCIPLES ══════════════════╗ -->
<h2><img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Gear.png" width="34"/> How I Build <sub><code>$ cat principles.md</code></sub></h2>

<table>
<tr>
<td width="50%">🧭 <b>Requirements first</b><br/>Every internship started with fuzzy asks. I turn them into clear APIs before writing code.</td>
<td width="50%">🛡️ <b>Fail gracefully</b><br/>Backoff retries, rate limits and expiring tokens beat error pages and leaks.</td>
</tr>
<tr>
<td width="50%">🧪 <b>Test what matters</b><br/>59 pytest tests on FareLens, plus API testing in Postman.</td>
<td width="50%">📝 <b>Leave a trail</b><br/>Every feature I hand over ships with documentation.</td>
</tr>
</table>

<img src="https://user-images.githubusercontent.com/74038190/212284100-561aa473-3905-4a80-b561-0d28506553ee.gif" width="100%">

<!-- ╔══════════════════ STATS ══════════════════╗ -->
<h2><img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Bar%20Chart.png" width="34"/> GitHub Stats <sub><code>$ git log --stats</code></sub></h2>

<div align="center">

<img width="49%" src="https://github-readme-stats.vercel.app/api?username=YOUR_GITHUB_USERNAME&show_icons=true&hide_border=true&count_private=true&include_all_commits=true&bg_color=0D1117&title_color=00FF9C&icon_color=00FF9C&text_color=C9D1D9&ring_color=00FF9C"/>
<img width="49%" src="https://streak-stats.demolab.com?user=YOUR_GITHUB_USERNAME&hide_border=true&background=0D1117&ring=00FF9C&fire=00FF9C&currStreakLabel=00FF9C&sideLabels=C9D1D9&dates=8B949E&currStreakNum=FFFFFF&sideNums=FFFFFF&stroke=30363D"/>

<img width="42%" src="https://github-readme-stats.vercel.app/api/top-langs/?username=YOUR_GITHUB_USERNAME&layout=compact&hide_border=true&langs_count=8&bg_color=0D1117&title_color=00FF9C&text_color=C9D1D9"/>
<img width="55%" src="https://leetcard.jacoblin.cool/YOUR_LEETCODE?theme=dark&font=Fira%20Code&ext=heatmap"/>

<img width="98%" src="https://github-readme-activity-graph.vercel.app/graph?username=YOUR_GITHUB_USERNAME&bg_color=0D1117&color=C9D1D9&line=00FF9C&point=FFFFFF&area=true&area_color=00FF9C&title_color=00FF9C&hide_border=true"/>

</div>

<h2><img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Activities/Trophy.png" width="34"/> Trophies & Achievements <sub><code>$ cat achievements.txt</code></sub></h2>

<div align="center">
<img src="https://github-profile-trophy.vercel.app/?username=YOUR_GITHUB_USERNAME&theme=matrix&no-frame=true&no-bg=true&margin-w=8&row=1&column=7"/>
</div>

| | Achievement |
|:--:|---|
| 🥇 | **Top 10 out of 100+ teams** at Hack Arena, IIIT Delhi |
| 🧩 | **500+ LeetCode** problems solved |
| 📜 | **Oracle Certified Foundations Associate, Agentic AI** (Aug 2026) |
| 🎓 | IBM SkillsBuild Front-End Web Development (2025) |
| ☁️ | AWS Solutions Architecture Job Simulation (2025) |

<!-- ╔══════════════════ EDUCATION ══════════════════╗ -->
<h2><img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Graduation%20Cap.png" width="34"/> Education</h2>

| 🎓 | Degree | Institution | Year | Score |
|:--:|---|---|:--:|:--:|
| 🏫 | B.Tech, Computer Science & Engineering | Guru Tegh Bahadur 4th Centenary Engineering College (GGSIPU), Delhi | 2023 – 2027 | **CGPA 8.2** |

<!-- ╔══════════════════ SNAKE ══════════════════╗ -->
<h2><img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Animals/Snake.png" width="34"/> Contribution Snake</h2>

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/YOUR_GITHUB_USERNAME/YOUR_GITHUB_USERNAME/output/github-snake-dark.svg"/>
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/YOUR_GITHUB_USERNAME/YOUR_GITHUB_USERNAME/output/github-snake.svg"/>
  <img alt="contribution snake" src="https://raw.githubusercontent.com/YOUR_GITHUB_USERNAME/YOUR_GITHUB_USERNAME/output/github-snake.svg"/>
</picture>
</div>

<img src="https://user-images.githubusercontent.com/74038190/212284100-561aa473-3905-4a80-b561-0d28506553ee.gif" width="100%">

<!-- ╔══════════════════ CONNECT ══════════════════╗ -->
<h2 align="center"><img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Hand%20gestures/Handshake.png" width="34"/> Let's Connect & Build Together</h2>

<div align="center">

<a href="#"><img src="https://img.shields.io/badge/🌐_Portfolio-Visit_my_site-00FF9C?style=for-the-badge&labelColor=0D1117"/></a>
<br/><br/>
<a href="https://linkedin.com/in/YOUR_LINKEDIN"><img src="https://img.shields.io/badge/LinkedIn-Connect_with_me-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white"/></a>
<a href="mailto:sumitkumar112206@gmail.com"><img src="https://img.shields.io/badge/Gmail-sumitkumar112206@gmail.com-D14836?style=for-the-badge&logo=gmail&logoColor=white"/></a>

<br/><br/>

<img src="https://quotes-github-readme.vercel.app/api?type=horizontal&theme=dark"/>

<br/>

```bash
sumit@delhi:~$ echo "Thanks for visiting! Let's build something reliable 🚀"
```

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:00FF9C,50:0B3D2E,100:0D1117&height=130&section=footer&animation=fadeIn"/>

</div>
