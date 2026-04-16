import requests
from PIL import Image
from google import genai
from io import BytesIO
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings


# Initialize Gemini client
client = genai.Client(api_key=settings.GEMINI_API_KEY)

@csrf_exempt
def img_position(request):
    if request.method == "POST" and request.FILES.get("image"):
        try:
            # Uploaded image PIL Image এ convert করা
            input_file = request.FILES["image"]

            # Load your image (replace with your image path or URL)
            # image_url = "/home/payerahmed/Music/photo.png"
            image = Image.open(input_file).convert("RGB")

            # response = requests.get(images)
            # image = Image.open(BytesIO(response.content))

            # Define your prompt
            prompt = "Detect all foreground objects in this image and return their bounding boxes in [ymin, xmin, ymax, xmax] format."

            # Call Gemini API
            response = client.models.generate_content(
                model="models/gemini-1.5-pro",  # Use the appropriate model version
                contents=[image, prompt]
            )

            # Parse and print bounding boxes
            print("Bounding Boxes:", response.text)

        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)}, status=500)

    return JsonResponse({"status": "error", "message": "Please POST an image file."}, status=400)
