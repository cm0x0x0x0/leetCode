
class User:
    def __init__(self):
        self.feed = []
        self.followers = {}
        self.followees = set()
        self.tweets = []

    def post(self, tweet):
        self.tweets.append(tweet)
        self.publish(tweet)

    def subscribe(self, tweet):
        self.feed.append(tweet)
        self.feed = self.feed[-10:]

    def publish(self, tweet):
        self.subscribe(tweet)

        for follower in self.followers.values():
            follower.subscribe(tweet)

    def getFeed(self):
        return [tweet[1] for tweet in self.feed[::-1]]

    def addFollower(self, userId, user):
        self.followers[userId] = user

    def removeFollower(self, userId):
        self.followers.pop(userId, None)


class Twitter:

    def __init__(self):
        self.users = {}
        self.time = 0

    def getUser(self, userId):
        if userId not in self.users:
            self.users[userId] = User()
        return self.users[userId]

    def rebuildFeed(self, user):
        tweets = list(user.tweets)

        for uid in user.followees:
            tweets.extend(self.users[uid].tweets)

        tweets.sort(key=lambda x: x[0])
        user.feed = tweets[-10:]

    def postTweet(self, userId: int, tweetId: int) -> None:
        user = self.getUser(userId)

        tweet = (self.time, tweetId)
        self.time += 1

        user.post(tweet)

    def getNewsFeed(self, userId: int) -> list[int]:
        if userId not in self.users:
            return []

        return self.users[userId].getFeed()

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId == followeeId:
            return

        follower = self.getUser(followerId)
        followee = self.getUser(followeeId)

        if followeeId in follower.followees:
            return

        follower.followees.add(followeeId)
        followee.addFollower(followerId, follower)

        self.rebuildFeed(follower)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId == followeeId:
            return

        if followerId not in self.users:
            return

        if followeeId not in self.users:
            return

        follower = self.users[followerId]
        followee = self.users[followeeId]

        if followeeId not in follower.followees:
            return

        follower.followees.remove(followeeId)
        followee.removeFollower(followerId)

        self.rebuildFeed(follower)
