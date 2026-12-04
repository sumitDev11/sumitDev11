<!-- ═══════════════ HEADER ═══════════════ -->
<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0D1117,50:1F6FEB,100:2F81F7&height=230&section=header&text=Sumit%20Kumar&fontSize=62&fontColor=ffffff&animation=fadeIn&fontAlignY=36&desc=Turning%20unclear%20requirements%20into%20reliable%20backends&descAlignY=56&descSize=18" width="100%"/>
</p>

<p align="center">
  <a href="https://git.io/typing-svg">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3000&pause=800&color=2F81F7&center=true&vCenter=true&width=700&lines=Backend+Engineer+%C2%B7+Java+%C2%B7+Python+%C2%B7+SQL;Shipped+software+for+DRDO%2C+AAI+%26+NICSI;Sub-100ms+ML+APIs+%C2%B7+5-service+microservices;Open+to+SWE+roles+%E2%80%94+Class+of+2027" alt="Typing SVG"/>
  </a>
</p>

<p align="center">
  <a href="https://linkedin.com/in/YOUR_LINKEDIN"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white"/></a>
  <a href="#"><img src="https://img.shields.io/badge/Portfolio-0D1117?style=for-the-badge&logo=googlechrome&logoColor=2F81F7"/></a>
  <a href="https://leetcode.com/YOUR_LEETCODE"><img src="https://img.shields.io/badge/LeetCode-500%2B-FFA116?style=for-the-badge&logo=leetcode&logoColor=black"/></a>
  <a href="mailto:sumitkumar112206@gmail.com"><img src="https://img.shields.io/badge/Gmail-D14836?style=for-the-badge&logo=gmail&logoColor=white"/></a>
  <img src="https://komarev.com/ghpvc/?username=YOUR_GITHUB_USERNAME&style=for-the-badge&color=2F81F7&label=PROFILE+VIEWS"/>
</p>

```bash
sumit@delhi:~$ whoami
> Sumit Kumar · Final-year B.Tech CSE · GGSIPU (2027) · CGPA 8.2

sumit@delhi:~$ cat status.txt
> 🟢 Software Developer Intern @ NICSI  |  Open to Software Engineer roles
```

<!-- ═══════════════ ABOUT ═══════════════ -->
## `$ cat SumitKumar.java`

```java
public class SumitKumar implements Engineer {

    private final String   base       = "Delhi, India";
    private final String[] languages  = { "Java", "Python", "SQL", "TypeScript", "C++" };
    private final String[] focus      = { "Backend APIs", "Microservices", "ML model serving" };
    private final String[] shippedFor = { "DRDO", "Airports Authority of India", "NICSI" };

    @Override
    public String approach() {
        return "Clarify the requirement → design the API → test it → document the handover";
    }

    public boolean isHiring(Company c) {
        return c.needs("Software Engineer") && c.batch() == 2027;   // ping me 📬
    }
}
```

<!-- ═══════════════ EXPERIENCE ═══════════════ -->
## `$ cat experience.log`

```mermaid
timeline
    title Where my code has run
    Sep 2025 : DRDO · SSPL : Live FFT signal tool (Python, PyQt5)
    Jun 2026 : Airports Authority of India : Airfare prediction API (XGBoost, FastAPI)
    Jul 2026 : NICSI : Govt. project monitoring system (Spring Boot, React)
```

| 🏛️ Organization | 👥 Built for | ⚙️ What I shipped | 📈 Impact |
|---|---|---|---|
| **DRDO (SSPL)** | Scientists reading magnetic-field signals | Live FFT desktop tool, sensor filtering scripts, automated report export | ![](https://img.shields.io/badge/analysis_time-−35%25-2F81F7?style=flat-square) ![](https://img.shields.io/badge/SNR-+25--30%25-2F81F7?style=flat-square) |
| **AAI** | Airfare analysts | XGBoost model on 300K+ flight records, served via FastAPI to a React dashboard | ![](https://img.shields.io/badge/latency-%3C100ms-2F81F7?style=flat-square) ![](https://img.shields.io/badge/R%C2%B2-0.973-2F81F7?style=flat-square) |
| **NICSI** | PMC, project managers, OAs, finance | Role-based access for 4 user groups, vendor-billing screens and APIs | ![](https://img.shields.io/badge/user_roles-4-2F81F7?style=flat-square) ![](https://img.shields.io/badge/status-in_production_dev-2ea043?style=flat-square) |

<!-- ═══════════════ PROJECTS ═══════════════ -->
## `$ ls ./featured-projects`

<table>
<tr>
<td width="50%" valign="top">

### 🧳 HireHeaven
**Job portal built on 5 microservices**

- Auth, user, job, payment and utils services, each in Docker
- JWT roles for job seekers and recruiters
- Redis reset tokens that expire in 15 min
- Razorpay subscriptions and QStash email queue
- Gemini resume analysis with backoff retries

![TS](https://img.shields.io/badge/-TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![Node](https://img.shields.io/badge/-Node.js-339933?style=flat-square&logo=nodedotjs&logoColor=white)
![Redis](https://img.shields.io/badge/-Redis-DC382D?style=flat-square&logo=redis&logoColor=white)
![Docker](https://img.shields.io/badge/-Docker-2496ED?style=flat-square&logo=docker&logoColor=white)

[**Code**](#) · [**Live Demo**](#)

</td>
<td width="50%" valign="top">

### ✈️ FareLens
**Flight fare prediction platform**

- FastAPI backend for a 4-person team
- Predictions, price history, watchlists and alerts
- JWT auth, rate limiting, Alembic migrations
- APScheduler for scheduled data refreshes
- **59 pytest tests** keeping it honest

![Python](https://img.shields.io/badge/-Python-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/-FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![Postgres](https://img.shields.io/badge/-PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![pytest](https://img.shields.io/badge/-pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white)

[**Code**](#) · [**Live Demo**](#)

</td>
</tr>
</table>

<details>
<summary><b>🔍 Peek inside HireHeaven's architecture</b></summary>
<br/>

```mermaid
flowchart LR
    C([Client]) --> AUTH[Auth]
    C --> USER[User]
    C --> JOB[Job]
    C --> PAY[Payment]
    C --> UTIL[Utils]
    AUTH --> R[(Redis)]
    AUTH & USER & JOB & PAY --> DB[(PostgreSQL)]
    PAY --> RZ{{Razorpay}}
    UTIL --> Q[[QStash Queue]] --> E([Email])
```

</details>

<!-- ═══════════════ PRINCIPLES ═══════════════ -->
## `$ cat how-i-build.md`

> 🧭 **Requirements first.** Each internship began with fuzzy asks, and I turn them into clear APIs.  
> 🛡️ **Fail gracefully.** Retries with backoff beat error pages.  
> 🧪 **Test what matters.** 59 tests on FareLens, plus API testing in Postman.  
> 📝 **Leave a trail.** Every feature I hand over comes with documentation.

<!-- ═══════════════ STACK ═══════════════ -->
## `$ ./stack --list`

<p align="center">
  <b>Languages</b><br/>
  <img src="https://skillicons.dev/icons?i=java,py,cpp,c,js,ts,html,css&theme=dark"/><br/><br/>
  <b>Frameworks</b><br/>
  <img src="https://skillicons.dev/icons?i=spring,fastapi,nodejs,express,react,nextjs&theme=dark"/><br/><br/>
  <b>Data & DevOps</b><br/>
  <img src="https://skillicons.dev/icons?i=postgres,mysql,mongodb,redis,supabase,docker,git,postman&theme=dark"/>
</p>

<!-- ═══════════════ STATS ═══════════════ -->
## `$ git log --stats`

<p align="center">
  <img height="170" src="https://github-readme-stats.vercel.app/api?username=YOUR_GITHUB_USERNAME&show_icons=true&theme=tokyonight&hide_border=true&include_all_commits=true&count_private=true"/>
  <img height="170" src="https://github-readme-stats.vercel.app/api/top-langs/?username=YOUR_GITHUB_USERNAME&layout=compact&theme=tokyonight&hide_border=true"/>
</p>
<p align="center">
  <img src="https://streak-stats.demolab.com?user=YOUR_GITHUB_USERNAME&theme=tokyonight&hide_border=true"/>
</p>
<p align="center">
  <img width="100%" src="https://github-readme-activity-graph.vercel.app/graph?username=YOUR_GITHUB_USERNAME&theme=tokyo-night&hide_border=true&area=true"/>
</p>

<details>
<summary><b>🧩 LeetCode grind (500+ solved)</b></summary>
<br/>
<p align="center">
  <img src="https://leetcard.jacoblin.cool/YOUR_LEETCODE?theme=dark&font=Fira%20Code&ext=heatmap"/>
</p>
</details>

<!-- ═══════════════ SNAKE ═══════════════ -->
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/YOUR_GITHUB_USERNAME/YOUR_GITHUB_USERNAME/output/github-snake-dark.svg"/>
    <img alt="contribution snake" src="https://raw.githubusercontent.com/YOUR_GITHUB_USERNAME/YOUR_GITHUB_USERNAME/output/github-snake.svg"/>
  </picture>
</p>

<!-- ═══════════════ ACHIEVEMENTS ═══════════════ -->
## `$ cat achievements.txt`

- 🥇 **Top 10 / 100+ teams** at Hack Arena, IIIT Delhi
- 🧩 **500+ LeetCode** problems solved
- 📜 **Oracle Certified Foundations Associate, Agentic AI** (2026)
- 🎓 IBM SkillsBuild Front-End Web Dev · AWS Solutions Architecture Job Simulation

```bash
sumit@delhi:~$ echo "Thanks for visiting! Let's build something reliable."
```

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:2F81F7,50:1F6FEB,100:0D1117&height=120&section=footer" width="100%"/>
</p>
