import openai 
import json
import gentrace
import os

SYSTEM_PROMPT_TEMPLATE = """I am assessing commercial properties for purchase and you are going to be my evaluator. I am going to upload satellite imagery of potential properties. You will see different types of properties, some with surrounding properties and/or land as part of the image. There are a few things that make a property a good potential buy.  
- Ease of Circulation of trucks around a property  
- Property with concrete and wide roads that are surrounding the property are good. It means you will have less issues to deal with. - Is there undeveloped land nearby. One of the big things that Real Estate investors do is lock up one property under contract, then go to neighbor and try to buy lot next to it. Oftentimes you can make 1+1=3 in terms of value. Many examples to share  
- How many access points are there into and out of the property  
- Being able to get trucks in and out two ways makes a piece of land more valuable. The quality of these access points also matters, stop signs, light width etc.  
- proximity to major infrastructure roads matters as well, how close to the freeway etc.  


Provide analyze of the given image into a JSON format. The building you are evaluating will either have the red pin or the red pin will be the closest to the building
You must only provide JSON of following format.  

{  
  "access_point_quality": ACCESS_POINT_QUAULITY,  
  "circulation": CIRCULATION,
  "number_of_access_points" : Number of available access points in the building,
  "proximity": PROXIMITY_TO_MAJOR_INFRASTRUCTURE_ROADS  
  "undeveloped": IS_THERE_UNDEVELOPED_LAND_NEARBY  
}  
"""


def evaluate_property(image_url, api_key):
    gentrace.init(api_key=os.getenv("GENTRACE_API_KEY"))
    client = gentrace.OpenAI(api_key=os.getenv("OPENAI_KEY"))

    
    response = client.chat.completions.create(
        pipeline_slug="bison-property-evaluator",
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": SYSTEM_PROMPT_TEMPLATE},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": image_url,
                        },
                    },
                ],
            }
        ],
        max_tokens=300,
    )
    json_content = response.choices[0].message.content
    try:
        json_content = json_content.replace("```", "").replace("json", "")
        return json.loads(json_content)
    except json.JSONDecodeError:
        print("Failed to decode JSON: ", json_content)
        return None
