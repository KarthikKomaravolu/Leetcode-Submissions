class Solution:
    def timeRequiredToBuy(self, tickets: List[int], k: int) -> int:
        return sum(min(tickets[i], tickets[k] if i <= k else tickets[k]-1) for i in range(len(tickets)))