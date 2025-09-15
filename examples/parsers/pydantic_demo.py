from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel, Field
from typing import  Optional
from environs import Env
env = Env()
env.read_env()
GOOGLE_API_KEY = env("GOOGLE_API_KEY")
model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

# Stucture data (Schema).
class Review(BaseModel):
    spacs: list[str] = Field(description="A list of key specifications of the product")
    summary: str = Field(description="A brief summary of the review")
    sentiment: str = Field(description="The overall sentiment of the review, e.g., positive, negative, neutral.")
    prons: Optional[list[str]] = Field(description="A list of pros of the product")
    cons: Optional[list[str]] = Field(description="A list of cons of the product")


stucture_model = model.with_structured_output(Review)
response = stucture_model.invoke(
    """
    The Google Pixel 8 arrives with plenty of promise, but after extended use, it’s clear that it struggles to justify its premium positioning. While Google emphasizes software longevity and AI-driven features, the overall experience feels underwhelming compared to competitors in the same price bracket.

Performance and Efficiency
Powered by the Tensor G3 chip, the Pixel 8 doesn’t quite match the speed and efficiency of rival devices running Qualcomm’s Snapdragon processors. Day-to-day tasks are generally smooth, but demanding applications and multitasking reveal noticeable slowdowns. The phone also tends to heat up under sustained use, which impacts comfort and performance.

Battery Life
Battery performance is a consistent drawback. Light users may manage a full day, but heavy or even moderate use pushes the phone to its limits. Fast charging is available but lags behind industry leaders, making power management more of a concern than it should be on a flagship device.

Display
The OLED panel is bright and serviceable, but it doesn’t deliver a significant leap forward from the Pixel 7. Competing models offer higher refresh rates, better HDR performance, and more immersive designs, leaving the Pixel 8’s screen feeling somewhat dated for its category.

Camera System
Google’s Pixel lineup has long been celebrated for camera quality, but the Pixel 8 doesn’t substantially advance the formula. Photos are still strong in well-lit conditions, but low-light performance is inconsistent, and image processing sometimes introduces excessive sharpness or noise. Video recording, an area where Google has traditionally lagged, remains behind what Apple and Samsung provide.

Long-Term Value
Google’s promise of seven years of software updates is commendable, but hardware limitations raise questions about how well the Pixel 8 will handle future demands. While longevity is a selling point, users may not see the benefit if the device already feels underpowered today.

Verdict
The Pixel 8 is a competent smartphone, but in a market crowded with stronger alternatives, it doesn’t stand out. Its modest improvements over the Pixel 7, coupled with lackluster performance and battery life, make it difficult to recommend at full price. For most buyers, better value and a more polished experience can be found elsewhere.
    """
)

response = dict(response)

for index, pros in enumerate(response['prons']):
    print(f'{index}: {pros}')
print("\n-------------------------------------------------------------------------------------\n")
for index, cons in enumerate(response['cons']):
    print(f'{index}: {cons}')