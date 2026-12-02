"""시간 선택 UI에서 받은 값을 검증하고 신고에 저장할 날짜·시각으로 변환합니다."""
from datetime import date, datetime, time


def default_range(current):
    return {
        "startDate": current.date().isoformat(),
        "endDate": current.date().isoformat(),
        "start": 0,
        "end": current.hour * 60 + current.minute,
    }


def parse_range(value):
    """브라우저 값을 신뢰하지 않고 날짜와 분 단위 시각을 서버에서 재검사합니다."""
    if not isinstance(value, dict):
        raise ValueError("날짜와 시각을 선택해 주세요.")
    if value.get("editing", False) is not False:
        raise ValueError("시간 선택 창에서 ‘선택 완료’를 눌러 주세요.")
    selected = []
    for field, clock in (("startDate", "start"), ("endDate", "end")):
        day, minutes = value.get(field), value.get(clock)
        if not isinstance(day, str) or len(day) != 10 or type(minutes) is not int or not 0 <= minutes < 1440:
            raise ValueError("날짜와 시각을 끝까지 선택해 주세요.")
        try:
            parsed = date.fromisoformat(day)
        except ValueError as exc:
            raise ValueError("날짜를 확인해 주세요.") from exc
        if parsed.isoformat() != day:
            raise ValueError("날짜를 확인해 주세요.")
        selected.append(datetime.combine(parsed, time(minutes // 60, minutes % 60)))
    if selected[0] > selected[1]:
        raise ValueError("종료 시각을 시작 시각 이후로 지정해 주세요.")
    return tuple(selected)
