from django.shortcuts import render

def home(request):
    context = {
        "name": "Amirhosein Ahmadi",
        "job": "Python & Django Developer",
        "phone": "+98-9046162364",
        "email": "amirhoseinahmadi1999aacc@gmail.com",
        "location": "Tehran, Iran",
        "github": "https://github.com/Amirhosein1999icewall",
        "linkedin": "https://www.linkedin.com/in/amirhosein-ahmadi-741552420/",
        
        "skills": [
            ("Python", 90),
            ("Django", 85),
            ("HTML5", 90),
            ("CSS3", 85),
            ("JavaScript", 70),
            ("Git & GitHub", 80),
            ("Microsoft Excel", 90),
            ("Freight Forwarding", 90),
    ]
    }

    return render(request, "portfolio/index.html", context)

    return render(request, 'portfolio/index.html')