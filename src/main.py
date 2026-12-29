import asyncio
import httpx
from apify import Actor

TEASER_URL = "https://getpermitday.com/teaser.json"


async def main() -> None:
    async with Actor:
        inp = await Actor.get_input() or {}
        raw_cities = inp.get("cities") or []
        wanted = {str(c).strip().lower() for c in raw_cities if str(c).strip()}
        include_sample = bool(inp.get("includeSamplePermits", True))

        async with httpx.AsyncClient(
            timeout=20.0,
            follow_redirects=True,
            headers={"User-Agent": "GetPermitDay-ApifyActor/1.0 (+https://getpermitday.com)"},
        ) as client:
            resp = await client.get(TEASER_URL)
            resp.raise_for_status()
            data = resp.json()

        pushed = 0
        for key, info in sorted(data.items()):
            if wanted and key.lower() not in wanted:
                continue
            if not isinstance(info, dict):
                continue

            item = {
                "type": "city_summary",
                "city_key": key,
                "name": info.get("name"),
                "updated": info.get("updated"),
                "homes_last_30_days": info.get("homes30"),
                "unique_builders_30_days": info.get("builders30"),
                "builder_phone_coverage_pct": info.get("phonePct"),
                "recent_weekly_counts": info.get("weeks", [])[-6:],
                "full_list_with_phones_url": f"https://getpermitday.com/home-builders-list/{key}/",
                "pricing": "$49/month flat for all covered cities (3-day free trial)",
            }
            await Actor.push_data(item)
            pushed += 1

            if include_sample:
                for row in info.get("sample") or []:
                    await Actor.push_data({
                        "type": "sample_permit",
                        "city_key": key,
                        "city_name": info.get("name"),
                        "date": row.get("date"),
                        "address": row.get("address"),
                        "sqft": row.get("sqft"),
                        "value": row.get("value"),
                        "builder_phone": "Included in full feed at https://getpermitday.com/",
                    })
                    pushed += 1

        Actor.log.info(f"Done. Pushed {pushed} records from GetPermitDay public feed.")


if __name__ == "__main__":
    asyncio.run(main())
