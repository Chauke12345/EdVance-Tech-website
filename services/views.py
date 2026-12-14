
from django.shortcuts import render

SERVICE_PAGES = [
    {
        "slug": "website-development",
        "name": "Business Website Development",
        "seo_title": "Business Website Design & Development | EdVance Tech",
        "seo_description": "Professional business website design and development in South Africa. Get a responsive website designed around your business goals.",
        "intro": "Professional websites that help businesses establish an online presence, showcase their services and connect with customers.",
        "details": "We develop business websites with clear navigation, responsive layouts and content structured around your products, services and customers.",
        "benefits": [
            "Responsive layouts for mobile, tablet and desktop.",
            "Professional business presentation.",
            "Search-engine-friendly page structure.",
            "Contact forms and enquiry pathways.",
            "Content and functionality tailored to your business.",
        ],
        "ideal_for": "Start-ups, small businesses, professional services and established companies.",
    },
    {
        "slug": "ecommerce-development",
        "name": "E-commerce Development",
        "seo_title": "E-commerce Website Development | EdVance Tech",
        "seo_description": "E-commerce website development for businesses selling products online, with product catalogues, shopping experiences and order management.",
        "intro": "Take your products online with an e-commerce experience designed to help customers browse, enquire and place orders.",
        "details": "We build online shopping solutions with product catalogues, customer-facing pages and order workflows suited to your business requirements.",
        "benefits": [
            "Online product catalogues.",
            "Product categories and descriptions.",
            "Shopping and ordering workflows.",
            "Customer enquiry functionality.",
            "Business-focused administration features.",
        ],
        "ideal_for": "Retailers, product businesses, wholesalers and entrepreneurs.",
    },
    {
        "slug": "custom-software-development",
        "name": "Custom Software Development",
        "seo_title": "Custom Software Development South Africa | EdVance Tech",
        "seo_description": "Custom software development for South African businesses. Build digital solutions around your operations, processes and business requirements.",
        "intro": "Software designed around the way your business actually works.",
        "details": "We develop tailored software solutions to help businesses organise information, manage workflows and address operational challenges.",
        "benefits": [
            "Business-specific functionality.",
            "Centralised information management.",
            "Custom workflows and processes.",
            "User roles and access controls where required.",
            "Solutions that can grow with your requirements.",
        ],
        "ideal_for": "Businesses that need more than an off-the-shelf software package.",
    },
    {
        "slug": "web-application-development",
        "name": "Web Application Development",
        "seo_title": "Web Application Development Services | EdVance Tech",
        "seo_description": "Web application development for businesses needing interactive online platforms, dashboards, customer portals and digital tools.",
        "intro": "Interactive online applications that make business services and processes accessible through the web.",
        "details": "We develop browser-based applications with interactive features, user accounts, dashboards and workflows based on project requirements.",
        "benefits": [
            "Interactive online functionality.",
            "User accounts and dashboards.",
            "Customer and staff portals.",
            "Database-driven applications.",
            "Access through modern web browsers.",
        ],
        "ideal_for": "Businesses, service providers, organisations and digital product founders.",
    },
    {
        "slug": "mobile-app-development",
        "name": "Mobile Applications and PWAs",
        "seo_title": "Mobile App & PWA Development | EdVance Tech",
        "seo_description": "Mobile-friendly application and progressive web app development for businesses that want customers and teams to access digital services on mobile devices.",
        "intro": "Mobile-friendly digital experiences that make your services accessible wherever your customers are.",
        "details": "We build responsive web applications and progressive web apps (PWAs), with installation and mobile functionality depending on the project requirements.",
        "benefits": [
            "Mobile-first user experiences.",
            "Progressive web app functionality.",
            "Installable web applications where supported.",
            "Mobile-friendly dashboards and workflows.",
            "Consistent experiences across supported devices.",
        ],
        "ideal_for": "Businesses that want mobile access to their digital services.",
    },
    {
        "slug": "business-automation",
        "name": "Business Process Automation",
        "seo_title": "Business Process Automation Solutions | EdVance Tech",
        "seo_description": "Business process automation solutions that help organise repetitive tasks, digital workflows, information and operational processes.",
        "intro": "Reduce repetitive manual work with digital workflows designed around your operations.",
        "details": "We assess business processes and develop practical digital tools to streamline selected tasks, information flows and internal workflows.",
        "benefits": [
            "Structured digital workflows.",
            "Reduced repetitive administration.",
            "Automated notifications where appropriate.",
            "Improved information organisation.",
            "Better visibility of business processes.",
        ],
        "ideal_for": "Small and growing businesses looking to improve operational efficiency.",
    },
    {
        "slug": "online-booking-systems",
        "name": "Online Booking Systems",
        "seo_title": "Online Booking System Development | EdVance Tech",
        "seo_description": "Online booking and appointment system development for clinics, service businesses and organisations that manage customer appointments.",
        "intro": "Make it easier for customers to request and manage appointments online.",
        "details": "We develop booking workflows that can include appointment requests, service information, booking administration and status management.",
        "benefits": [
            "Online appointment requests.",
            "Service and availability information.",
            "Booking administration.",
            "Appointment status management.",
            "Customer-friendly booking experiences.",
        ],
        "ideal_for": "Clinics, consultants, salons and appointment-based businesses.",
    },
    {
        "slug": "business-management-systems",
        "name": "Business Management Systems",
        "seo_title": "Business Management System Development | EdVance Tech",
        "seo_description": "Business management system development for organisations that need digital tools to manage customers, operations, records and workflows.",
        "intro": "Bring important business activities together in organised digital systems.",
        "details": "We build management platforms around business requirements, with relevant dashboards, records, administration tools and operational workflows.",
        "benefits": [
            "Centralised business records.",
            "Operational dashboards.",
            "Customer and staff management features.",
            "Role-based access where required.",
            "Custom reporting and workflow options.",
        ],
        "ideal_for": "Growing businesses and organisations with multiple operational processes.",
    },
]



SERVICE_ENRICHMENT = {
    "website-development": {
        "use_cases": [
            "A start-up introducing its business and services online.",
            "A professional service provider that needs a clear enquiry pathway.",
            "An established company updating an outdated website.",
            "A small business that needs a mobile-friendly online presence.",
        ],
        "faqs": [
            {
                "question": "What should a business website include?",
                "answer": "This depends on the business. Common sections include a homepage, company information, service pages, contact details and enquiry forms."
            },
            {
                "question": "Can my website work on mobile phones?",
                "answer": "Yes. Responsive layouts can be developed to adapt to mobile phones, tablets and desktop screens."
            },
            {
                "question": "Can I add more pages or features later?",
                "answer": "The website can be planned with future changes in mind. Additional pages and features can be scoped as your requirements develop."
            },
        ],
    },
    "ecommerce-development": {
        "use_cases": [
            "Retail businesses that want to present products online.",
            "Entrepreneurs creating an online product catalogue.",
            "Wholesalers that need structured product information.",
            "Businesses that want customers to enquire or order online.",
        ],
        "faqs": [
            {
                "question": "Can customers browse products online?",
                "answer": "Yes. An e-commerce solution can include product listings, categories, descriptions and product images."
            },
            {
                "question": "Can an online store accept payments?",
                "answer": "Payment gateway integration can be considered as part of the project, subject to the selected provider, account requirements and technical scope."
            },
            {
                "question": "Can the business manage its products and orders?",
                "answer": "Administration features for products and order workflows can be included according to the agreed requirements."
            },
        ],
    },
    "custom-software-development": {
        "use_cases": [
            "A business managing information across disconnected spreadsheets.",
            "An organisation with processes that do not fit standard software.",
            "A company that needs a purpose-built internal system.",
            "A business looking to organise records and operational workflows.",
        ],
        "faqs": [
            {
                "question": "What is custom software development?",
                "answer": "It is the development of software around a particular organisation's requirements, processes and users rather than relying entirely on an off-the-shelf product."
            },
            {
                "question": "Can software be designed around our existing workflow?",
                "answer": "Yes. The first step is to understand your current process and identify which requirements should be supported by the software."
            },
            {
                "question": "Can the system be expanded later?",
                "answer": "Future enhancements can be planned into the project approach. The options depend on the original architecture and the new requirements."
            },
        ],
    },
    "web-application-development": {
        "use_cases": [
            "A business that needs a browser-based operational dashboard.",
            "An organisation that needs separate staff and customer access.",
            "A service provider developing an interactive online platform.",
            "A business replacing manual workflows with an online application.",
        ],
        "faqs": [
            {
                "question": "What is the difference between a website and a web application?",
                "answer": "A website mainly presents information, while a web application provides interactive functionality such as accounts, dashboards, records and workflows."
            },
            {
                "question": "Can users have different access levels?",
                "answer": "User roles and permissions can be designed according to the application's requirements."
            },
            {
                "question": "Does a web application need to be installed?",
                "answer": "Most web applications are accessed through a browser. The access method and any installation options depend on the solution."
            },
        ],
    },
    "mobile-app-development": {
        "use_cases": [
            "A business that wants customers to access services on mobile devices.",
            "A team that needs mobile-friendly operational tools.",
            "An organisation exploring an installable progressive web app.",
            "A company that wants a responsive experience across screen sizes.",
        ],
        "faqs": [
            {
                "question": "What is a progressive web app?",
                "answer": "A progressive web app is a web application that can provide selected app-like features through supported browsers and devices."
            },
            {
                "question": "Can a PWA be installed on a phone?",
                "answer": "Installation is supported on many modern devices and browsers, but availability and behaviour vary by platform."
            },
            {
                "question": "Do you develop native Android and iOS applications?",
                "answer": "Our listed offering focuses on mobile-friendly web applications and PWAs. Native application requirements should be discussed separately before being scoped."
            },
        ],
    },
    "business-automation": {
        "use_cases": [
            "A business repeating the same administrative tasks every day.",
            "A team that transfers information manually between processes.",
            "An organisation that needs more structured task workflows.",
            "A company that wants selected notifications or process steps automated.",
        ],
        "faqs": [
            {
                "question": "Which business processes can be automated?",
                "answer": "Potential areas include data collection, task routing, notifications and internal workflow steps. The right opportunities depend on how your business currently operates."
            },
            {
                "question": "Does automation mean removing staff from a process?",
                "answer": "Not necessarily. Automation can support staff by reducing repetitive administration while keeping people involved in decisions and approvals."
            },
            {
                "question": "How do you identify what should be automated?",
                "answer": "We first review the existing process, identify repetitive steps and discuss which changes are practical and appropriate."
            },
        ],
    },
    "online-booking-systems": {
        "use_cases": [
            "Clinics receiving appointment requests from patients.",
            "Salons and consultants managing customer appointments.",
            "Service businesses coordinating bookings.",
            "Organisations that need a central place to review booking requests.",
        ],
        "faqs": [
            {
                "question": "Can customers request appointments online?",
                "answer": "Yes. Online appointment request forms and booking workflows can be developed around the services offered by the business."
            },
            {
                "question": "Can staff manage booking requests?",
                "answer": "A booking administration area can be included so authorised staff can review and update booking statuses."
            },
            {
                "question": "Can customers choose available appointment times?",
                "answer": "Availability selection can be included where the business has defined scheduling rules and the required functionality is part of the agreed scope."
            },
        ],
    },
    "business-management-systems": {
        "use_cases": [
            "A growing company managing customers and operational records.",
            "An organisation that needs a centralised administration platform.",
            "A business coordinating staff, tasks and internal processes.",
            "A company that needs dashboards for selected business information.",
        ],
        "faqs": [
            {
                "question": "What is a business management system?",
                "answer": "It is a digital platform that helps an organisation manage selected activities such as records, customers, staff, tasks and operational workflows."
            },
            {
                "question": "Can different employees have different permissions?",
                "answer": "Role-based access can be designed to control which parts of the system different users can access."
            },
            {
                "question": "Can reports and dashboards be included?",
                "answer": "Dashboards and reports can be developed around the information the business needs to monitor and the data available in the system."
            },
        ],
    },
}

PROJECT_PROCESS = [
    "Requirements discussion: understand your business, users and objectives.",
    "Scope and planning: agree on the proposed features and project priorities.",
    "Design and development: build the solution around the agreed requirements.",
    "Testing and review: check the work and gather feedback before handover.",
    "Handover: provide the completed agreed solution and discuss next steps.",
]

for service in SERVICE_PAGES:
    extra = SERVICE_ENRICHMENT.get(service["slug"])
    if extra is None:
        raise ValueError("Missing enrichment for " + service["slug"])
    service.update(extra)
    service["project_process"] = PROJECT_PROCESS



def service_list(request):
    return render(
        request,
        "services/service_list.html",
        {"services": SERVICE_PAGES},
    )


def service_detail(request, slug):
    service = next(
        (item for item in SERVICE_PAGES if item["slug"] == slug),
        None
    )

    if service is None:
        from django.http import Http404
        raise Http404("Service not found")

    return render(
        request,
        "services/service_detail.html",
        {"service": service},
    )
