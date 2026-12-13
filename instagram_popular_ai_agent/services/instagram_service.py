from dotenv import load_dotenv 
from services.base_http_client import BaseHTTPClient 
import os 
import instaloader 


load_dotenv()

class InstagramService:
    def __init__(self):
        self.client = BaseHTTPClient(os.environ["SERP_BASE_URL"])
        self.apiKey = os.environ["SERP_API_KEY"]
        self.popularPostsMap = {

        }
        self.loader = instaloader.Instaloader()

    def _handleError(self, message : str):
        print("Error", message)
        return {
            "status": "error", 
            "message": message 
        }

    def searchPopularPosts(self, query : str):
        try:
            qpParams = {
                "engine": "instagram_popular", 
                "api_key": self.apiKey, 
                "keyword": query 
            }
            response = self.client.getCall("search", qpParams=qpParams)
            results = []
            if "popular_results" in response:
                popularResults = response["popular_results"]
                keys = ["id", "play_count", "shortcode", "link"]
                for popularResult in popularResults:
                    obj = {}
                    for key in keys:
                        if key in popularResult:
                            obj[key] = popularResult[key]
                    if "id" in popularResult:
                        self.popularPostsMap[popularResult["id"]] = popularResult
                    results.append(obj)
            return results 
        except Exception as e:
            return self._handleError(str(e))

    def getPopularPostDetails(self, popularPostId : str):
        if popularPostId in self.popularPostsMap:
            return self.popularPostsMap[popularPostId]
        return self._handleError("popular post id doesn't exist")

    def getUserDetails(self, profileId : str):
        try:
            qpParams = {
                "api_key": self.apiKey,
                "engine": "instagram_profile",
                "profile_id": profileId
            }
            response = self.client.getCall("search", qpParams=qpParams)
            results = {}
            if "profile_results" in response:
                results = response["profile_results"]
            return results 
        except Exception as e:
            return self._handleError(str(e))

    def downloadInstaReel(self, reelShortCode : str, fileName : str):
        try:
            post = instaloader.Post.from_shortcode(self.loader.context, reelShortCode)
            return BaseHTTPClient.downloadFile(post.video_url, fileName=fileName)
        except Exception as e:
            return self._handleError(str(e))

