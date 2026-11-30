from collections import defaultdict
import heapq

class Twitter:

    def __init__(self):
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.time, tweetId))
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        result = []
        pq = []

        users = self.following[userId] | {userId}

        for user in users:
            if self.tweets[user]:
                i = len(self.tweets[user]) - 1
                time, tweetId = self.tweets[user][i]
                pq.append((-time, tweetId, user, i))

        heapq.heapify(pq)

        while pq and len(result) < 10:
            time, tweetId, user, i = heapq.heappop(pq)
            result.append(tweetId)

            if i > 0:
                i -= 1
                time, tweetId = self.tweets[user][i]
                heapq.heappush(pq, (-time, tweetId, user, i))

        return result

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)