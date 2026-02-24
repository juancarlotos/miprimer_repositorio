#!/usr/bin/env python3
"""Extrae eventos de un calendario público en formato ICS para un día y los muestra en tabla."""

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from datetime import datetime
from urllib.request import urlopen


@dataclass
class Event:
    start: datetime
    end: datetime | None
    summary: str
    location: str


def unfold_ics_lines(raw_text: str) -> list[str]:
    """Une líneas continuadas del formato iCalendar (folding)."""
    lines: list[str] = []
    for line in raw_text.splitlines():
        if line.startswith((" ", "\t")) and lines:
            lines[-1] += line[1:]
        else:
            lines.append(line)
    return lines


def parse_ics_datetime(value: str) -> datetime:
    if value.endswith("Z"):
        value = value[:-1]
    for fmt in ("%Y%m%dT%H%M%S", "%Y%m%dT%H%M"):
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue
    raise ValueError(f"No se pudo parsear fecha/hora ICS: {value}")


def parse_events(ics_text: str) -> list[Event]:
    lines = unfold_ics_lines(ics_text)
    events: list[Event] = []
    in_event = False
    data: dict[str, str] = {}

    for line in lines:
        if line == "BEGIN:VEVENT":
            in_event = True
            data = {}
            continue
        if line == "END:VEVENT" and in_event:
            in_event = False
            dtstart = data.get("DTSTART")
            if dtstart:
                start = parse_ics_datetime(dtstart)
                end = parse_ics_datetime(data["DTEND"]) if "DTEND" in data else None
                events.append(
                    Event(
                        start=start,
                        end=end,
                        summary=data.get("SUMMARY", "(Sin título)"),
                        location=data.get("LOCATION", ""),
                    )
                )
            continue
        if not in_event or ":" not in line:
            continue

        key, value = line.split(":", 1)
        key = key.split(";", 1)[0]
        data[key] = value

    return events


def events_for_day(events: list[Event], day: datetime) -> list[Event]:
    return sorted(
        [event for event in events if event.start.date() == day.date()],
        key=lambda event: event.start,
    )


def print_markdown_table(events: list[Event]) -> None:
    print("| Hora inicio | Hora fin | Evento | Lugar |")
    print("|---|---|---|---|")
    for event in events:
        start_txt = event.start.strftime("%H:%M")
        end_txt = event.end.strftime("%H:%M") if event.end else ""
        print(f"| {start_txt} | {end_txt} | {event.summary} | {event.location} |")


def export_csv(events: list[Event], path: str) -> None:
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["hora_inicio", "hora_fin", "evento", "lugar"])
        for event in events:
            writer.writerow(
                [
                    event.start.strftime("%H:%M"),
                    event.end.strftime("%H:%M") if event.end else "",
                    event.summary,
                    event.location,
                ]
            )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Consulta un calendario público ICS y muestra eventos de un día en formato tabla."
    )
    parser.add_argument("ics_url", help="URL pública del calendario en formato .ics")
    parser.add_argument("day", help="Día a consultar, formato YYYY-MM-DD")
    parser.add_argument("--csv", dest="csv_path", help="Ruta para exportar la tabla como CSV")

    args = parser.parse_args()
    day = datetime.strptime(args.day, "%Y-%m-%d")

    with urlopen(args.ics_url) as response:
        ics_text = response.read().decode("utf-8", errors="replace")

    events = events_for_day(parse_events(ics_text), day)

    if not events:
        print("No se encontraron eventos para ese día.")
        return

    print_markdown_table(events)

    if args.csv_path:
        export_csv(events, args.csv_path)
        print(f"\nCSV generado en: {args.csv_path}")


if __name__ == "__main__":
    main()
