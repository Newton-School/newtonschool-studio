export const bookingUrl = "https://cal.com/newton-school-studio/scoping-call";

// TODO(hritvik): add the approved NewtonSchool Studio LinkedIn URL.
export const linkedInUrl = "";

export const problemStates = [
  { icon: "window", title: "A product that needs to reach the market", body: "Turn a validated idea or stalled prototype into a product people can use, operate and pay for." },
  { icon: "workflow", title: "A workflow trapped in manual operations", body: "Replace spreadsheets, paper and repeated coordination with software built around the real process." },
  { icon: "spark", title: "An AI prototype that needs to become dependable", body: "Add evaluation, human review, data controls and production infrastructure around the model." },
  { icon: "rescue", title: "A product that has reached a technical wall", body: "Find the constraint, repair the system and create a path for the next stage of growth." },
  { icon: "integration", title: "Systems that need to work together", body: "Connect tools, data and teams through reliable APIs, event flows and operational interfaces." },
  { icon: "research", title: "An ambitious technical question", body: "Research the unknowns, test the risky assumptions and build evidence before a larger investment." },
] as const;

export const idealCustomers = [
  {
    label: "PRIMARY ICP",
    title: "Seed to Series A startups",
    icon: "art-startup" as const,
    body: "A validated product need, an urgent launch or enterprise commitment, and a small team that cannot move every workstream at once.",
    signals: ["Validated need", "4 to 16 week milestone", "Founder or product owner"],
  },
  {
    label: "SECONDARY ICP",
    title: "Product and operations teams",
    icon: "art-operations" as const,
    body: "An important workflow or product backlog with measurable impact, but no dedicated team available to take it through production.",
    signals: ["Measurable baseline", "Named problem owner", "System and user access"],
  },
  {
    label: "SELECTIVE ICP",
    title: "Universities and institutions",
    icon: "art-institution" as const,
    body: "A cross-department process that needs phased modernisation, with a senior sponsor and an internal owner for adoption.",
    signals: ["Approved sponsor", "Phased scope", "Handover owner"],
  },
] as const;

export const ecosystemProof = [
  { value: "80%", label: "less manual administrative work", project: "RishiVerse", href: "/work/rishiverse" },
  { value: "5", label: "sales channels using one shared inventory", project: "Zuvees", href: "/work/zuvees" },
  { value: "13", label: "states of scheme data standardised", project: "IIT Roorkee", href: "/work/iitr-collaboration" },
  { value: "5 types", label: "of exterior object detected per photo", project: "FieldVue", href: "/work/maverick-fieldvue" },
] as const;

export const ecosystemPrinciples = [
  { number: "01", title: "A named technical owner", body: "One owner remains accountable for architecture, technical risk, quality and release acceptance through handover." },
  { number: "02", title: "A focused engineering pod", body: "Full-time student engineers from Newton School of Technology work inside the pod under that technical owner." },
  { number: "03", title: "Review before release", body: "Every change is reviewed against explicit acceptance criteria before it ships." },
  { number: "04", title: "Ownership moves to you", body: "Code, decisions, documentation, runbooks and access transfer cleanly to your team." },
] as const;

export const studentProjects = [
  {
    number: "01",
    title: "An AI product in 24 hours",
    label: "Blinkit hackathon",
    body: "NST students moved from an open problem to a working AI product during a 24-hour build.",
    image: "/nst-ecosystem/blinkit-hackathon.avif",
    alt: "NST students coding during the Blinkit 24-hour hackathon",
  },
  {
    number: "02",
    title: "A 15 kg combat robot",
    label: "Physical systems",
    body: "First-year builders designed and assembled a combat robot as a working mechanical and control system.",
    image: "/nst-ecosystem/combat-robot.avif",
    alt: "NST students presenting the 15 kg combat robot they built",
  },
  {
    number: "03",
    title: "A neo-satellite in seven days",
    label: "First-semester build",
    body: "A student team built a neo-satellite during its first semester, compressing a complex system into a seven-day sprint.",
    image: "/nst-ecosystem/satellite.avif",
    alt: "Illustration for the neo-satellite built by NST students in seven days",
  },
] as const;

export const iitrTestimonial = {
  quote: "Not every innovation has to end in a patent or product; some should become public infrastructure.",
  name: "Ram Manohar Singh",
  role: "Associate Professor, IIT Roorkee",
  source: "https://www.indiatoday.in/education-today/featurephilia/story/ai-tool-built-by-8-students-helping-iits-map-and-fix-indias-welfare-gap-2835539-2025-12-13",
} as const;

export const deliveryForces = [
  { title: "Problem ownership", body: "We define the outcome, users, constraints and decisions before work is divided into tasks." },
  { title: "Technical judgment", body: "Experienced product and technical owners make the architecture and trade-off decisions that shape the system." },
  { title: "Parallel engineering", body: "A focused pod moves product, backend, data, quality and deployment forward as one delivery system." },
  { title: "AI capacity and verification", body: "AI accelerates research and implementation. People remain responsible for evidence, integration and release decisions." },
] as const;

export const deliveryGates = [
  { title: "Problem contract", body: "The outcome, users, constraints and success measures are explicit." },
  { title: "System contract", body: "Architecture, interfaces, data boundaries and failure paths are agreed." },
  { title: "Executable acceptance", body: "Critical behaviour is expressed through testable acceptance criteria." },
  { title: "Production evidence", body: "The system is tested in the environment and conditions it must survive." },
  { title: "Ownership transfer", body: "Code, decisions, runbooks and operating context move to your team." },
] as const;

export const aiComparison = [
  ["Generate and explore quickly", "Decide what deserves to be built"],
  ["Complete bounded implementation tasks", "Coordinate the whole system and its dependencies"],
  ["Produce possible solutions", "Prove one against users, constraints and failure cases"],
  ["Accelerate an individual", "Run research, build, quality and launch in parallel"],
  ["Preserve a conversation", "Leave code, decisions, runbooks and ownership"],
] as const;

export const packages = [
  {
    featured: true,
    title: "Problem and Architecture Sprint",
    icon: "blueprint" as const,
    time: "2 to 3 weeks",
    useWhen: "The problem is important, but the right product or technical path is still unclear.",
    deliverables: ["Problem contract", "Architecture and risk map", "Prioritised delivery plan"],
    success: "Your team can make a confident build decision with scope, evidence and trade-offs in view.",
    clientNeeds: "Access to decision-makers, users and relevant systems.",
  },
  {
    title: "Production Pilot",
    icon: "rocket" as const,
    time: "4 to 8 weeks",
    useWhen: "One critical workflow or technical assumption needs to be proven with real users and data.",
    deliverables: ["Working product slice", "Production deployment", "Validation evidence and next-step plan"],
    success: "The riskiest part of the product works outside a demo environment.",
    clientNeeds: "A named owner, user access and timely domain decisions.",
  },
  {
    title: "Product Build",
    icon: "blocks" as const,
    time: "8 to 16 weeks",
    useWhen: "The outcome is clear and a complete product or operational system needs to reach production.",
    deliverables: ["Core product workflows", "Quality and operational controls", "Deployment, documentation and handover"],
    success: "Users can complete the target workflow and your team can operate the system.",
    clientNeeds: "Product decisions, domain access and a launch owner.",
  },
  {
    title: "System Rescue and Acceleration",
    icon: "bolt" as const,
    time: "Scoped after assessment",
    useWhen: "A product is slow, unstable, blocked by architecture or accumulating delivery risk.",
    deliverables: ["Constraint and failure analysis", "Prioritised remediation", "Measured implementation changes"],
    success: "The limiting constraint is removed and the team has a safer path forward.",
    clientNeeds: "Repository, infrastructure and operational access.",
  },
  {
    title: "Managed Product System",
    icon: "gear" as const,
    time: "Ongoing · monthly",
    useWhen: "A live product needs continuous improvement, reliable releases and retained technical context.",
    deliverables: ["Planned feature delivery", "Operational and defect response", "Release evidence and decision records"],
    success: "The product improves on a predictable cadence without losing system ownership.",
    clientNeeds: "A shared roadmap, product owner and access to users and metrics.",
  },
  {
    title: "Applied Technology Research Sprint",
    icon: "lens" as const,
    time: "Scoped in stages",
    useWhen: "A technical unknown must be tested before a larger product, AI or infrastructure decision.",
    deliverables: ["Research brief and falsifiable question", "Reproducible experiment or prototype", "Evidence, limitations and recommendation"],
    success: "Your team can make a go, change or stop decision with evidence.",
    clientNeeds: "A named domain expert, relevant data or environment access, and a decision the research must inform.",
  },
] as const;

export const trustItems = [
  {
    title: "NDA before access",
    icon: "lock" as const,
    body: "Every pod member signs an NDA before they see your code or data.",
  },
  {
    title: "Work in your environment",
    icon: "server" as const,
    body: "We work in your repositories, cloud accounts and tools.",
  },
  {
    title: "No live customer data by default",
    icon: "database" as const,
    body: "We only use live customer data with your written approval.",
  },
  {
    title: "Approved AI tools only",
    icon: "chip" as const,
    body: "You agree which tools can touch your code, and a person reviews every change.",
  },
  {
    title: "Access removed at handover",
    icon: "key" as const,
    body: "Every credential is revoked when the engagement closes.",
  },
  {
    title: "You own what we build",
    icon: "flag" as const,
    body: "IP, warranty and support terms are set in the statement of work.",
  },
] as const;

export const stackHighlights = [
  {
    group: "Product interfaces",
    icon: "devices" as const,
    body: "Web and mobile interfaces built around real workflows.",
    items: ["TypeScript", "React", "Next.js", "Remix", "React Native", "Expo"],
    proof: { label: "See FieldVue", slug: "maverick-fieldvue" },
  },
  {
    group: "Services and integration",
    icon: "plug" as const,
    body: "APIs, events and integrations that keep operations in sync.",
    items: ["Node.js", "Express", "Django REST", "GraphQL", "Shopify", "Celery"],
    proof: { label: "See Zuvees", slug: "zuvees" },
  },
  {
    group: "Data and AI",
    icon: "brain" as const,
    body: "Transactional data, scraping pipelines and AI with human review.",
    items: ["PostgreSQL", "MongoDB", "DynamoDB", "Redis", "Vertex AI Gemini", "Roboflow"],
    proof: { label: "See IIT Roorkee", slug: "iitr-collaboration" },
  },
  {
    group: "Cloud and operations",
    icon: "cloud" as const,
    body: "Infrastructure and delivery pipelines built with the product.",
    items: ["AWS", "Docker", "Nginx", "GitHub Actions", "EventBridge", "Step Functions"],
    proof: { label: "See RishiVerse", slug: "rishiverse" },
  },
] as const;

export const faqs = [
  { q: "Who is accountable for the outcome?", a: "Every engagement has a named technical owner. They own the architecture, technical risk, quality standard and release acceptance through handover." },
  { q: "Who writes the code?", a: "Student engineers from Newton School of Technology work full-time as members of the engineering pod. Experienced technical owners direct the work, and the studio remains accountable for the delivered system." },
  { q: "How do you use AI in delivery?", a: "We use AI to accelerate research, implementation and testing. Outputs still pass through defined acceptance criteria, system-level review and production evidence before release." },
  { q: "How do you control quality?", a: "Each engagement moves through five evidence gates: problem contract, system contract, executable acceptance, production evidence and ownership transfer." },
  { q: "Do you bill hourly?", a: "No. We agree on a defined outcome, scope and timeline. When uncertainty is high, we begin with a problem and architecture sprint." },
  { q: "Can you reduce the price?", a: "We reduce scope or phase delivery. The price stays tied to the outcome and evidence expected from the engagement." },
  { q: "Who owns the code and IP?", a: "You do. IP ownership, warranty and support terms are set in the statement of work before the engagement starts." },
  { q: "What happens after handover?", a: "Code, documentation, runbooks and access move to your team, and our access is removed. Support and warranty terms are set in the statement of work. The Managed Product System is available if you want continued delivery." },
  { q: "Can you work with our existing stack?", a: "Yes. We first assess its reliability, supportability and fit for the outcome, then work inside it or recommend a focused change." },
] as const;
