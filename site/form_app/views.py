from django.shortcuts import redirect, render


def index(request):
    return render(request, "form_app/index.html")


def result(request):
    if request.method != "POST":
        return redirect("index")

    name = request.POST.get("name", "").strip()
    age_value = request.POST.get("age", "")
    phone_number = request.POST.get("phone_number", "").strip()
    id_card = request.FILES.get("id_card")

    try:
        age = int(age_value)
    except ValueError:
        status = "Status: Invalid age"
    else:
        if age > 18:
            demo_gender = "Male" if len(name) % 2 == 0 else "Female"
            status = f"Status: Adult - {demo_gender} (demo heuristic)"
        else:
            status = "Status: Minor"

    return render(
        request,
        "form_app/result.html",
        {
            "name": name,
            "age": age_value,
            "phone_number": phone_number,
            "id_card_name": id_card.name if id_card else "No file uploaded",
            "status": status,
            "download_data": {
                "name": name,
                "age": age_value,
                "phone_number": phone_number,
                "id_card": id_card.name if id_card else None,
                "status": status,
            },
        },
    )