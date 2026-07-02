from ddgs import DDGS


class WebSearch:

    def search(self, query: str):

        try:

            with DDGS() as ddgs:

                results = list(
                    ddgs.text(
                        query,
                        max_results=5
                    )
                )

            if not results:
                return "لم أجد نتائج."

            answer = ""

            for i, result in enumerate(results, start=1):

                answer += (
                    f"{i}. {result['title']}\n"
                    f"{result['body']}\n"
                    f"{result['href']}\n\n"
                )

            return answer

        except Exception as e:

            return f"❌ خطأ أثناء البحث:\n{e}"