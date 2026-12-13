from tools.insta_tools import getPopularPostDetails, getProfileDetails, downloadReel, searchPopularPosts
from typing import Dict 
import json 

def writeFile(fileName : str, data : Dict):
    with open(fileName, "w") as f:
        f.write(json.dumps(data))
    print(f"Writing data to {fileName}")

if __name__ == "__main__":
    popularPosts = searchPopularPosts("ice cream")
    writeFile("test_ice_cream.json", popularPosts)
    if len(popularPosts) > 0:
        writeFile("test_popular_post_details.json", getPopularPostDetails(popularPosts[0]["id"]))
        response = downloadReel(popularPosts[0]["shortcode"], fileName="test_reel.mp4")
        writeFile("test_reel_resp.json", response)