/* =========================================================
   CONTENT LAYER · js/data.js
   All content shown on the home page lives here.
   To change the site, edit this file — not the HTML.
   ========================================================= */
window.SITE = {

  /* ---------- Settings ---------- */
  config: {
    githubUser: 'zaidmuzaffar',
    // Formspree: create a free form at formspree.io and paste its ID (e.g. 'xyzabcd').
    formspreeId: 'xkjjljog',
    // GoatCounter: create a free site at goatcounter.com and paste its code (e.g. 'zaidmuzaffar').
    goatcounter: 'zaidmuzaffar'
  },

  /* ---------- Who I am ---------- */
  profile: {
    name: 'Zaid Muzaffar',
    role: 'Cloud & DevOps Engineer',
    email: 'zaidmuzaffar81@gmail.com',
    location: 'Islamabad, Pakistan',
    linkedin: 'https://www.linkedin.com/in/zaid-muzaffar-57329237a/',
    github: 'https://github.com/zaidmuzaffar',
    cv: 'docs/Zaid_Muzaffar_CV.pdf',
    roles: ['Cloud & DevOps Engineer', 'CI/CD · Docker · Kubernetes', 'AWS: IAM · VPC · S3', 'Builder of AI that ships']
  },

  /* ---------- Page sections (drives nav, system map, palette, scroll progress) ---------- */
  sections: [
    { id: 'map',      num: '00', name: 'system map', title: 'System map',  service: 'Overview',   desc: 'how this site is laid out' },
    { id: 'about',    num: '01', name: 'about',      title: 'About me',    service: 'About',      desc: 'who I am' },
    { id: 'journey',  num: '02', name: 'experience', title: 'Experience',  service: 'Experience', desc: 'internship & journey' },
    { id: 'projects', num: '03', name: 'projects',   title: 'Projects',    service: 'Projects',   desc: 'case studies & demos' },
    { id: 'stack',    num: '04', name: 'stack',      title: 'Stack',       service: 'Stack',      desc: 'skills & certifications' },
    { id: 'console',  num: '05', name: 'console',    title: 'Console',     service: 'Console',    desc: 'terminal & activity' },
    { id: 'contact',  num: '06', name: 'contact',    title: 'Contact',     service: 'Contact',    desc: 'say hello' }
  ],

  /* ---------- Quick facts (About) ---------- */
  facts: [
    { k: 'ROLE', v: 'Cloud & DevOps Engineer' },
    { k: 'DEGREE', v: 'BS Computer Science · 2026' },
    { k: 'UNIVERSITY', v: 'COMSATS Islamabad, Abbottabad' },
    { k: 'LOCATION', v: 'Islamabad, Pakistan' }
  ],

  /* ---------- Experience ---------- */
  experience: [
    {
      role: 'Cloud & DevOps Intern',
      org: 'Skill Set Go EduTech',
      type: 'Internship · Virtual',
      period: '4 weeks · 160 hours · completed 15 Oct 2026',
      summary: 'An industry-oriented, week-by-week internship covering the core DevOps toolchain, documented in my Skill Go Lab repository. Finished with an overall performance rating of Excellent.',
      highlights: [
        'Linux system administration and shell scripting',
        'Containerised an Nginx web app with Docker and Docker Compose',
        'GitHub Actions workflow that builds the Docker image on every push',
        'Deployed the app to Kubernetes (Minikube) with a Deployment and NodePort Service',
        'Kubernetes ConfigMaps and Secrets for configuration',
        'Terraform fundamentals: init, plan and apply workflow'
      ],
      stats: [
        { n: '16+', k: 'practical tasks' },
        { n: '3', k: 'mini projects' },
        { n: '2', k: 'major projects' },
        { n: '160', k: 'hours' }
      ],
      tools: ['Docker', 'Kubernetes', 'Minikube', 'kubectl', 'Terraform', 'GitHub Actions', 'Linux', 'Bash', 'Git & GitHub', 'Zenhub'],
      id: 'Internship ID: SSG/REG/B1/0457',
      certificate: 'docs/Cloud_DevOps_Internship_Certificate_Zaid_Muzaffar.pdf',
      certificateImage: 'assets/cert-internship.jpg',
      certificateLarge: 'assets/cert-internship-large.jpg',
      repo: 'https://github.com/zaidmuzaffar/SkillSetGo-Cloud-Devops-Internship'
    }
  ],

  /* ---------- Journey ---------- */
  timeline: [
    { when: '2021', title: 'Started BS Computer Science', text: 'COMSATS University Islamabad, Abbottabad Campus' },
    { when: 'during', title: 'Shipped my first production app', text: 'A full-stack web app on Firebase, used every day — see Projects' },
    { when: '2026', title: 'Final Year Project & graduation', text: 'Lawyer–Client Matching Web Platform · React, Node.js, MongoDB' },
    { when: 'Oct 2026', title: 'Cloud & DevOps Internship — Skill Set Go EduTech', text: '4 weeks, 160 hours: Docker, Kubernetes, Terraform, GitHub Actions and a deployed capstone project' },
    { when: '2026', title: 'IBM DevOps & Software Engineering track', text: 'Coursera: DevOps, Cloud Computing, Agile & Scrum, Software Engineering, Git & GitHub' },
    { when: 'now', title: 'Cloud & DevOps Engineer', text: 'CI/CD pipelines, Docker & Kubernetes, AWS (IAM, VPC, S3), infrastructure as code', now: true }
  ],

  /* ---------- Projects ---------- */
  filters: [
    { id: 'all', label: 'All' },
    { id: 'cloud', label: 'Cloud & DevOps' },
    { id: 'ai', label: 'AI' },
    { id: 'mobile', label: 'Mobile' },
    { id: 'desktop', label: 'Desktop' },
    { id: 'web', label: 'Web' }
  ],
  projects: [
    {
      title: 'ShopOps Platform — Production DevOps Pipeline', status: 'done', statusText: 'DONE · 8/8', cats: ['cloud'],
      desc: 'A DevOps project run like real company work (ticket PLAT-101): an inventory API and PostgreSQL taken from laptop to production in eight phases, on a $0 budget. Docker, CI with Trivy, Terraform on AWS with OIDC, Kubernetes with Helm, Argo CD GitOps, Prometheus/Grafana, tested backups, Sealed Secrets and TLS, then run like production: Slack alerts, a runbook, a postmortem, a game day and a week on AWS, where a destroyed server was back with its data in 13 minutes.',

      stack: 'Node.js · PostgreSQL · Docker · GitHub Actions · Trivy · Terraform · AWS · Kubernetes · Helm · Argo CD · Prometheus · Grafana · Alertmanager · cert-manager · k6',
      links: [
        { label: 'Case study →', href: 'projects/shopops-platform.html', main: true },
        { label: 'Code ↗', href: 'https://github.com/zaidmuzaffar/shopops-platform' },
        { label: 'Pipeline runs ↗', href: 'https://github.com/zaidmuzaffar/shopops-platform/actions' }
      ]
    },
    {
      title: 'Star Pump House — Shop Management System', status: 'live', statusText: 'LIVE', cats: ['web', 'cloud', 'ai'],
      desc: 'The system a family hardware shop runs on every day: stock in units and feet, cash/credit sales, supplier and wholesale accounts, daily cash closing, profit reports, salesman logins and an AI assistant that answers in English or Roman Urdu.',
      stack: 'JavaScript · Firebase Auth · Firestore · Hosting · Gemini · App Check',
      demo: { email: 'demo@starpumphouse.com', password: 'Star123@' },
      links: [
        { label: 'Live demo ↗', href: 'https://starpumphouse.web.app', main: true },
        { label: 'Code ↗', href: 'https://github.com/zaidmuzaffar/star-pump-house' },
        { label: 'Case study →', href: 'projects/star-pump-house.html' },
        { label: 'PDF ↗', href: 'https://github.com/zaidmuzaffar/star-pump-house/blob/main/docs/Star_Pump_House_Full_Case_Study.pdf' }
      ]
    },
    {
      title: 'Skill Go Lab — DevOps Internship Lab', status: 'done', statusText: 'DONE', cats: ['cloud'],
      desc: 'My 4-week internship lab, week by week: Linux administration, an Nginx app containerised with Docker and Compose, a GitHub Actions workflow that builds the image on every push, a Minikube deployment with ConfigMaps and Secrets, and Terraform basics.',
      stack: 'Linux · Docker · Docker Compose · GitHub Actions · Kubernetes (Minikube) · Terraform',
      links: [
        { label: 'Code ↗', href: 'https://github.com/zaidmuzaffar/SkillSetGo-Cloud-Devops-Internship', main: true }
      ]
    },
    {
      title: 'Vigil — Fall Detection & Live Location', status: 'done', statusText: 'DONE', cats: ['mobile', 'ai', 'cloud'],
      desc: 'A safety app for everyone. An on-device neural network detects falls; if you don\'t answer "Are you okay?", your circle gets a full-screen alert with your live location. Fine-tuning on my own phone recordings cut false alarms about 4× (17.1 → 4.3 per hour). SOS, invite-link circles and helper tracking with ETA.',
      stack: 'Flutter · Firebase · TensorFlow Lite · 1D CNN · Colab',
      links: [
        { label: 'Case study →', href: 'projects/vigil.html', main: true },
        { label: 'Download APK ↓', href: 'https://github.com/zaidmuzaffar/vigil/releases/latest/download/Vigil-arm64.apk' },
        { label: 'Code ↗', href: 'https://github.com/zaidmuzaffar/vigil' },
        { label: 'How it works (PDF) ↓', href: 'docs/Vigil_How_It_Works.pdf' },
        { label: 'Project site ↗', href: 'https://vigil-7fa6b.web.app' },
        { label: 'PDF ↓', href: 'docs/Vigil_Case_Study.pdf' }
      ]
    },
    {
      title: 'EdgeSlide — Trackpad Media Remote for Mac', status: 'live', statusText: 'RELEASED', cats: ['desktop', 'cloud'],
      desc: 'A free, open-source menu bar app. Hold Option and a colourful copy of the trackpad appears on screen: slide for volume and brightness, swipe to skip, lift on a button to press it. Redesigned after the first version so it no longer needs the Accessibility permission. GitHub Actions tests every push, and a version tag builds, verifies and publishes the DMG.',
      stack: 'Swift · SwiftUI · AppKit · Core Audio · GitHub Actions',
      links: [
        { label: 'Case study →', href: 'projects/edgeslide.html', main: true },
        { label: 'Download for Mac ↓', href: 'https://github.com/zaidmuzaffar/EdgeSlide/releases/latest' },
        { label: 'Code ↗', href: 'https://github.com/zaidmuzaffar/EdgeSlide' },
        { label: 'Pipeline runs ↗', href: 'https://github.com/zaidmuzaffar/EdgeSlide/actions' }
      ]
    },
    {
      title: '"Mac" — Voice AI Assistant for macOS', status: 'build', statusText: 'IN BUILD', cats: ['ai', 'desktop'],
      desc: 'An always-on assistant that wakes on its name, talks back in Urdu or English, and actually controls the laptop: WhatsApp messages, YouTube, screenshots, volume — with spoken confirmation before anything destructive.',
      stack: 'Python · Gemini Live API · Ollama (Qwen 2.5 14B) · macOS automation',
      links: [
        { label: 'Case study →', href: 'projects/voice-assistant.html', main: true },
        { label: 'PDF ↓', href: 'docs/Voice_Assistant_Case_Study.pdf' }
      ]
    },
    {
      title: 'Linux System Administration Automation', status: 'done', statusText: 'DONE', cats: ['cloud'],
      desc: 'Modular Bash scripts that automate daily operations: user access management, environment setup, process monitoring, log parsing and health checks — version-controlled and documented in Git.',
      stack: 'Linux · Bash · Git & GitHub',
      links: [
        { label: 'Case study →', href: 'projects/linux-automation.html', main: true },
        { label: 'PDF ↓', href: 'docs/Linux_Automation_Case_Study.pdf' }
      ]
    },
    {
      title: 'Lawyer–Client Matching Platform', status: 'done', statusText: 'DONE · FYP', cats: ['web'],
      desc: 'Final year project: a web platform that matches clients with lawyers by expertise and search criteria, with MongoDB schemas, REST APIs and payment processing.',
      stack: 'React · Node.js · Express · MongoDB · REST',
      links: [
        { label: 'Case study →', href: 'projects/lawyer-client.html', main: true },
        { label: 'PDF ↓', href: 'docs/Lawyer_Client_Platform_Case_Study.pdf' }
      ]
    },
    {
      title: 'Roman-Urdu Scam Message Detector', status: 'next', statusText: 'NEXT', cats: ['ai'],
      desc: 'Detects scam SMS and WhatsApp messages written in Roman Urdu, with a built-in phishing link check. Next on the build list.',
      stack: 'Python · NLP', links: []
    },
    {
      title: 'Gesture Control', status: 'next', statusText: 'NEXT', cats: ['ai'],
      desc: 'Webcam hand tracking to control a laptop: air cursor, air click and trackpad-style swipes, on Mac and Windows.',
      stack: 'Computer vision', links: []
    }
  ],

  /* ---------- Stack ---------- */
  skills: [
    { group: 'CI/CD & AUTOMATION', items: ['CI/CD pipelines', 'GitHub Actions', 'Trivy image scanning', 'GHCR', 'Git & GitHub', 'Bash / shell scripting', 'Agile / Scrum', 'Zenhub'] },
    { group: 'CONTAINERS & IaC', items: ['Docker', 'Containers', 'Docker Compose', 'Kubernetes', 'Minikube', 'kubectl', 'ConfigMaps & Secrets', 'Terraform'] },
    { group: 'CLOUD (AWS)', items: ['IAM', 'VPC', 'S3', 'EC2', 'Route 53', 'Load Balancing & Auto Scaling'] },
    { group: 'SYSTEMS & NETWORKING', items: ['Linux administration', 'Networking (subnets, routing, DNS)', 'Firebase Hosting'] },
    { group: 'AI / ML', items: ['Python', 'TensorFlow Lite', 'Google Colab', 'Gemini API', 'Ollama'] },
    { group: 'WEB, DATA & MOBILE', items: ['JavaScript', 'React', 'Node.js', 'Express', 'Firestore', 'PostgreSQL', 'MongoDB', 'REST APIs', 'Flutter'] }
  ],
  certs: [
    { name: 'Cloud & DevOps Internship — Skill Set Go EduTech', href: 'docs/Cloud_DevOps_Internship_Certificate_Zaid_Muzaffar.pdf', tag: 'PDF ↓', download: true },
    { name: 'Introduction to DevOps', href: 'https://www.coursera.org/account/accomplishments/verify/ID5UOQ95D0QG' },
    { name: 'Introduction to Cloud Computing', href: 'https://www.coursera.org/account/accomplishments/verify/BLP5F4L1Z822' },
    { name: 'Agile Development and Scrum', href: 'https://www.coursera.org/account/accomplishments/verify/RV1DV08NWGEQ' },
    { name: 'Introduction to Software Engineering', href: 'https://www.coursera.org/account/accomplishments/verify/320E4Z1HD7JE' },
    { name: 'Getting Started with Git and GitHub', href: 'https://coursera.org/verify/EG8VQBHHNTO5' }
  ],
  certsIssuer: 'Skill Set Go EduTech · IBM DevOps & Software Engineering (Coursera)',
  languages: [
    { name: 'English', level: 'C1 · proficient' },
    { name: 'Urdu', level: 'native' },
    { name: 'Pashto', level: 'native' }
  ],

  /* ---------- Recommendations ----------
     Add real quotes only, with the person's permission. The block stays hidden while this list is empty.
     Example: { quote: '…', name: 'Dr. Name', role: 'Head of CS, COMSATS Abbottabad' } */
  recommendations: [],

  /* ---------- System map: external services ---------- */
  external: [
    { name: 'GitHub', meta: 'source code', href: 'https://github.com/zaidmuzaffar' },
    { name: 'LinkedIn', meta: 'profile', href: 'https://www.linkedin.com/in/zaid-muzaffar-57329237a/' },
    { name: 'Live demos', meta: 'Firebase Hosting', href: 'https://starpumphouse.web.app' }
  ]
};
