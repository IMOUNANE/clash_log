from datetime import datetime
from typing import List, Dict, Optional

def filter_by_date_data(
    data: List[Dict],
    start: Optional[str] = None,
    end: Optional[str] = None
) -> List[Dict]:
    """Filters items according to the date range (YYYY-MM-DD)."""
    if not start and not end:
        return data

    start_dt = datetime.strptime(start, "%Y-%m-%d") if start else None
    end_dt = datetime.strptime(end, "%Y-%m-%d") if end else None

    filtered = []
    for item in data:
        if "date" not in item:
            continue
        item_date = datetime.strptime(item["date"], "%Y-%m-%d")
        if start_dt and item_date < start_dt:
            continue
        if end_dt and item_date > end_dt:
            continue
        filtered.append(item)

    return filtered


def sort_data(
    data: List[Dict],
    orderby: str ,
    order: str 
) -> List[Dict]:
    """Sorts the list according to orderby and order (asc/desc)."""
    reverse = order.lower() == "desc"

    if all(orderby in item for item in data):
        data.sort(key=lambda x: x[orderby], reverse=reverse)
    return data


def limit_data(
    data: List[Dict],
    limit: int = None
) -> List[Dict]:
    """Limits the number of returned items."""
  
    if limit and limit > 0:
        return data[:limit]
    return data


def apply_filters(data: List[Dict], args: Dict) -> List[Dict]:
    """Applies all filters (dates, sorting, limit) on the JSON."""
    
    data = filter_by_date_data(data, args.get("start"), args.get("end"))
    data = sort_data(data, args.get("orderby","battleTime")  , args.get("order", "desc"))
    data = limit_data(data, int(args.get("limit")))

    return data
