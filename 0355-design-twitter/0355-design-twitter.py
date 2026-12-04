class Twitter:
    def __init__(self):
        self.time = 0
        self.tweets = []
        self.following = {}

    def postTweet(self, userId, tweetId):
        self.time += 1
        self.tweets.append((self.time, userId, tweetId))

    def getNewsFeed(self, userId):
        followees = self.following.get(userId, set()) | {userId}
        feed = [
            (t, tweet) for t, u, tweet in self.tweets
            if u in followees
        ]
        feed.sort(reverse=True)
        return [tweet for _, tweet in feed[:10]]

    def follow(self, followerId, followeeId):
        if followerId != followeeId:
            self.following.setdefault(followerId, set()).add(followeeId)

    def unfollow(self, followerId, followeeId):
        self.following.get(followerId, set()).discard(followeeId)