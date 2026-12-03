import csv
from datetime import datetime

# Demonstration estimates in INR, per person, starting from Delhi.
# Format: (name, category, return_transport, nightly_stay, daily_food, daily_activity, places)
DESTINATIONS = [
    ('Jaipur', 'heritage', 1200, 900, 500, 400, ('City Palace', 'Amber Fort', 'Hawa Mahal')),
    ('Agra', 'heritage', 800, 800, 450, 500, ('Taj Mahal', 'Agra Fort', 'Mehtab Bagh')),
    ('Rishikesh', 'nature', 1400, 900, 500, 300, ('Triveni Ghat', 'Ram Jhula', 'Local market')),
    ('Shimla', 'nature', 2200, 1200, 600, 400, ('Mall Road', 'The Ridge', 'Jakhoo Temple')),
    ('Goa', 'beach', 6500, 1500, 700, 500, ('Miramar Beach', 'Old Goa', 'Panjim')),
    ('Amritsar', 'heritage', 1800, 900, 500, 300, ('Golden Temple', 'Partition Museum', 'Local market')),
    ('Udaipur', 'heritage', 2600, 1100, 550, 500, ('City Palace', 'Lake Pichola', 'Saheliyon Ki Bari')),
    ('Nainital', 'nature', 1800, 1100, 550, 350, ('Naini Lake', 'Mall Road', 'Eco Cave Gardens'))
]
FIELDS = ('date', 'destination', 'days', 'budget', 'cost', 'preference')


class Destination:
    """Domain entity representing a travel destination and its pricing model."""

    def __init__(self, record):
        self.name = record[0].strip().title()
        self.category = record[1].strip().lower()
        self._transport = record[2]
        self._hotel = record[3]
        self._food = record[4]
        self._activity = record[5]
        self.places = record[6]
        self.raw_tuple = record

    def estimate_cost(self, days):
        stay_cost = 0 if days <= 1 else self._hotel * (days - 1)
        return {
            'transport': self._transport,
            'stay': stay_cost,
            'food': self._food * days,
            'activities': self._activity * days,
        }

    def matches_preference(self, preference):
        pref_clean = preference.strip().lower()
        return pref_clean == 'any' or pref_clean == self.category


class ScoredTrip(Destination):
    """Evaluated trip option inheriting destination cost logic and adding ranking score."""

    def __init__(self, record, days, budget, preference):
        super().__init__(record)
        self.days = days
        self.budget = budget
        self.breakdown = self.estimate_cost(days)
        self.cost = sum(self.breakdown.values())
        bonus = 60 if self.matches_preference(preference) else 0
        self.score = bonus + 40 * (budget - self.cost) / budget


def positive_int(prompt, maximum=None):
    while True:
        raw = input(prompt).strip()
        if not raw.isdigit():
            print('Enter a valid positive whole number' + (f' (1-{maximum}).' if maximum else '.'))
            continue
        value = int(raw)
        if value > 0 and (maximum is None or value <= maximum):
            return value
        print('Enter a valid positive whole number' + (f' (1-{maximum}).' if maximum else '.'))


def estimate(destination, days):
    return Destination(destination).estimate_cost(days)


def recommend(budget, days, preference):
    results = []
    for record in DESTINATIONS:
        trip = ScoredTrip(record, days, budget, preference)
        if trip.cost > budget:
            continue
        results.append({
            'destination': record,
            'cost': trip.cost,
            'score': trip.score,
        })
    return sorted(results, key=lambda item: item['score'], reverse=True)


def itinerary(destination, days):
    places = destination[6]
    plan = []
    for day in range(1, days + 1):
        activity = places[day - 1] if day <= len(places) else 'Flexible sightseeing / rest'
        plan.append(f'Day {day}: {activity}')
    return plan


def format_breakdown(breakdown):
    labels = list(breakdown.keys())
    amounts = list(breakdown.values())
    lines = []
    for label, amount in zip(labels, amounts):
        lines.append(f'{label.strip().title()}: Rs {amount}')
    return lines


def save_trip(result, days, budget, preference, filename='trips.csv'):
    clean_pref = preference.strip().lower()
    with open(filename, 'a+', newline='', encoding='utf-8') as file:
        file.seek(0)
        empty = not file.read(1)
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        if empty:
            writer.writeheader()
        writer.writerow({
            'date': datetime.now().strftime('%Y-%m-%d %H:%M'),
            'destination': result['destination'][0].strip().title(),
            'days': days,
            'budget': budget,
            'cost': result['cost'],
            'preference': clean_pref,
        })


def history(filename='trips.csv'):
    try:
        with open(filename, newline='', encoding='utf-8') as file:
            rows = list(csv.DictReader(file))
            if not rows:
                print('No saved trips yet.')
                return
            for row in rows:
                dest_title = row['destination'].strip().title()
                print(f"{row['date']} | {dest_title} | {row['days']} days | Rs {row['cost']}")
    except FileNotFoundError:
        print('No saved trips yet.')
    except (OSError, KeyError):
        print('Unable to read trip history.')


def plan_trip():
    budget = positive_int('Budget per person (Rs): ')
    days = positive_int('Number of days (1-14): ', 14)
    categories = {destination[1].strip().lower() for destination in DESTINATIONS}
    categories.add('any')

    preference = input('Preference (heritage/nature/beach/any): ').strip().lower()
    while preference not in categories:
        preference = input('Choose heritage, nature, beach or any: ').strip().lower()

    results = recommend(budget, days, preference)
    if not results:
        minimum = min(sum(estimate(d, days).values()) for d in DESTINATIONS)
        print(f'No affordable destination. Minimum estimated budget: Rs {minimum}.')
        return

    print('\nRANKED RECOMMENDATIONS')
    for rank, result in enumerate(results, start=1):
        name_clean = result['destination'][0].strip().title()
        print(f"{rank}. {name_clean} | Rs {result['cost']} | Score {result['score']:.1f}/100")

    selection = positive_int('Select destination number: ', len(results))
    result = results[selection - 1]
    destination = result['destination']
    dest_name = destination[0].strip().title()

    breakdown = estimate(destination, days)
    print(f'\nTRIP PLAN: {dest_name}')
    for line in format_breakdown(breakdown):
        print(line)
    print(f"Total: Rs {result['cost']} | Remaining: Rs {budget - result['cost']}")
    for line in itinerary(destination, days):
        print(line)

    save_choice = input('Save trip? (y/n): ').strip().lower()
    if save_choice == 'y':
        try:
            save_trip(result, days, budget, preference)
            print('Trip saved successfully.')
        except OSError:
            print('Could not save trip.')
    elif save_choice == 'n':
        pass
    else:
        print('Trip not saved.')


def main():
    print('AI TRIP PLANNER | Rule-based travel recommendations')
    print('Demo estimates from Delhi; not live prices or bookings.')
    while True:
        print('\n1. Plan a trip\n2. View saved trips\n3. Exit')
        choice = input('Choice: ').strip()
        if choice == '1':
            plan_trip()
        elif choice == '2':
            history()
        elif choice == '3':
            print('Thank you!')
            break
        else:
            print('Invalid menu choice.')


if __name__ == '__main__':
    main()
