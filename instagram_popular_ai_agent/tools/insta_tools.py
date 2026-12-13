from services.instagram_service import InstagramService 

instagramService = InstagramService()

def searchPopularPosts(keyword : str):
    print(f"Calling searchPopularPosts tool for {keyword}")
    return instagramService.searchPopularPosts(query=keyword)

def getPopularPostDetails(popularPostId : str):
    print(f"Calling getPopularPostDetails tool for {popularPostId}")
    return instagramService.getPopularPostDetails(popularPostId=popularPostId)

def getProfileDetails(profileId : str):
    print(f"Calling getProfileDetails tool for {profileId}")
    return instagramService.getUserDetails(profileId=profileId)

def downloadReel(reelShortCode : str, fileName : str):
    print(f"Calling downloadReel tool for {reelShortCode} to {fileName}")
    return instagramService.downloadInstaReel(reelShortCode=reelShortCode, fileName=fileName)

def writeHTML(htmlStr : str, fileName : str):
    print(f"Calling writeHTML tool for {fileName}")
    with open(fileName, "w") as f:
        f.write(htmlStr)
    return {
        "status": "success",
        "message": f"Written html to {fileName}"
    }

def getTools():
    tools = []
    tools.append(searchPopularPosts)
    tools.append(getPopularPostDetails)
    tools.append(getProfileDetails)
    tools.append(writeHTML)
    tools.append(downloadReel)
    return tools