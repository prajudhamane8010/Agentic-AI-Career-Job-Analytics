
from duckduckgo_search import DDGS


def search_jobs(job_role, location="India", max_results=10):

    query = (
        f'"{job_role}" internship OR jobs '
        f'{location} apply vacancy'
    )

    try:
        with DDGS() as search:
            results = search.text(
                query,
                max_results=max_results
            )

        job_list = []

        for result in results:

            title = result.get("title", "")
            link = result.get("href", "")
            description = result.get("body", "")

            # Ignore unrelated general websites
            if not title or not link:
                continue

            job_list.append({
                "title": title,
                "link": link,
                "description": description
            })

        return job_list

    except Exception as error:
        print("Job search error:", error)
        return []


if __name__ == "__main__":

    jobs = search_jobs("Python Developer Internship", "India")

    if jobs:
        for index, job in enumerate(jobs, 1):
            print(f"\nJob {index}")
            print("Title:", job["title"])
            print("Description:", job["description"])
            print("Link:", job["link"])
    else:
        print("No job results found. Try again.")
