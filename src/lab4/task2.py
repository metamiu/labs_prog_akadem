import sys


class Respondent:
    def __init__(self, fio, age):
        self.fio = fio
        self.age = age


class AgeGroup:
    def __init__(self, min_age, max_age):
        self.min_age = min_age
        self.max_age = max_age 
        self.members = []

    def contains(self, age):
        if age < self.min_age:
            return False
        if self.max_age is None:
            return True
        return age <= self.max_age

    def add(self, person):
        self.members.append(person)

    def label(self):
        if self.max_age is None:
            return str(self.min_age) + "+"
        return str(self.min_age) + "-" + str(self.max_age)

    def _compare(self, a, b):
        if a.age > b.age:
            return -1
        if a.age < b.age:
            return 1

        if a.fio < b.fio:
            return -1
        if a.fio > b.fio:
            return 1

        return 0

    def _quick_sort(self, left, right):
        i = left
        j = right
        pivot = self.members[(left + right) // 2]

        while i <= j:
            while self._compare(self.members[i], pivot) < 0:
                i += 1
            while self._compare(self.members[j], pivot) > 0:
                j -= 1

            if i <= j:
                tmp = self.members[i]
                self.members[i] = self.members[j]
                self.members[j] = tmp
                i += 1
                j -= 1

        if left < j:
            self._quick_sort(left, j)
        if i < right:
            self._quick_sort(i, right)

    def sort_members(self):
        if len(self.members) <= 1:
            return
        self._quick_sort(0, len(self.members) - 1)

    def format_line(self):
        result = self.label() + ": "
        i = 0
        while i < len(self.members):
            p = self.members[i]
            result += p.fio + " (" + str(p.age) + ")"
            if i != len(self.members) - 1:
                result += ", "
            i += 1
        return result


class AgeGrouper:
    def __init__(self, borders):
        self.groups = []
        self._build_groups(borders)

    def _build_groups(self, borders):
        if len(borders) == 0:
            self.groups.append(AgeGroup(0, None))
            return

        current_min = 0
        i = 0
        while i < len(borders):
            b = borders[i]
            self.groups.append(AgeGroup(current_min, b))
            current_min = b + 1
            i += 1

        self.groups.append(AgeGroup(current_min, None))

    def add_person(self, person):
        i = 0
        while i < len(self.groups):
            g = self.groups[i]
            if g.contains(person.age):
                g.add(person)
                return
            i += 1


class SurveyApp:
    def __init__(self, argv):
        borders = self._parse_borders(argv)
        self.grouper = AgeGrouper(borders)

    def _parse_borders(self, argv):
        borders = []
        i = 0
        while i < len(argv):
            borders.append(int(argv[i]))
            i += 1
        return borders

    def _parse_respondent_line(self, line):
        comma_pos = line.rfind(",")
        if comma_pos == -1:
            return None

        fio = line[:comma_pos].strip()
        age_text = line[comma_pos + 1:].strip()

        if fio == "" or age_text == "":
            return None

        age = int(age_text)
        return Respondent(fio, age)

    def run(self):
        for line in sys.stdin:
            line = line.strip()
            if line == "END":
                break
            if line == "":
                continue

            person = self._parse_respondent_line(line)
            if person is not None:
                self.grouper.add_person(person)

        self._print_result()

    def _print_result(self):
        i = 0
        while i < len(self.grouper.groups):
            self.grouper.groups[i].sort_members()
            i += 1

        i = len(self.grouper.groups) - 1
        while i >= 0:
            g = self.grouper.groups[i]
            if len(g.members) > 0:
                print(g.format_line())
            i -= 1


def main():
    app = SurveyApp(sys.argv[1:])
    app.run()


if __name__ == "__main__":
    main()
