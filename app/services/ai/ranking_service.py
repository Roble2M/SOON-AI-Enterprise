class RankingService:

    def rank(
        self,
        results: list[dict],
        limit: int = 5,
    ) -> list[dict]:

        ranked = []

        for item in results:

            score = item["score"]

            if item["type"] == "semantic":
                final_score = score * 0.7

            elif item["type"] == "keyword":
                final_score = score * 0.3

            else:
                final_score = score

            item["final_score"] = final_score

            ranked.append(item)

        ranked.sort(
            key=lambda x: x["final_score"],
            reverse=True,
        )

        return ranked[:limit]


ranking_service = RankingService()