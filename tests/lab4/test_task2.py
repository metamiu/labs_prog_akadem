import unittest
import io
from unittest.mock import patch

from lab4.task2 import Respondent, AgeGroup, AgeGrouper, SurveyApp


class Task2Tests(unittest.TestCase):
    def test_agegroup_contains_borders(self):
        g = AgeGroup(0, 18)
        self.assertTrue(g.contains(0))
        self.assertTrue(g.contains(18))
        self.assertFalse(g.contains(19))

        g2 = AgeGroup(101, None)
        self.assertFalse(g2.contains(100))
        self.assertTrue(g2.contains(101))
        self.assertTrue(g2.contains(123))

    def test_agegroup_label(self):
        g = AgeGroup(0, 18)
        self.assertEqual(g.label(), "0-18")

        g2 = AgeGroup(101, None)
        self.assertEqual(g2.label(), "101+")

    def test_sort_members_rules(self):
        g = AgeGroup(0, 200)

        g.add(Respondent("B", 20))
        g.add(Respondent("A", 20))
        g.add(Respondent("C", 25))
        g.add(Respondent("D", 18))

        g.sort_members()

        self.assertEqual(g.members[0].fio, "C")
        self.assertEqual(g.members[0].age, 25)

        self.assertEqual(g.members[1].fio, "A")
        self.assertEqual(g.members[1].age, 20)

        self.assertEqual(g.members[2].fio, "B")
        self.assertEqual(g.members[2].age, 20)

        self.assertEqual(g.members[3].fio, "D")
        self.assertEqual(g.members[3].age, 18)

    def test_format_line(self):
        g = AgeGroup(0, 18)
        g.add(Respondent("Иванов Иван", 15))
        g.add(Respondent("Петров Петр", 7))
        g.sort_members()
        self.assertEqual(g.format_line(), "0-18: Иванов Иван (15), Петров Петр (7)")

    def test_grouper_build_groups(self):
        borders = [18, 25, 35, 45, 60, 80, 100]
        grouper = AgeGrouper(borders)

        self.assertEqual(grouper.groups[0].label(), "0-18")
        self.assertEqual(grouper.groups[1].label(), "19-25")
        self.assertEqual(grouper.groups[2].label(), "26-35")
        self.assertEqual(grouper.groups[len(grouper.groups) - 1].label(), "101+")

    def test_add_person_goes_to_correct_group(self):
        borders = [18, 25]
        grouper = AgeGrouper(borders)

        p1 = Respondent("A", 18)
        p2 = Respondent("B", 19)
        p3 = Respondent("C", 26)

        grouper.add_person(p1)
        grouper.add_person(p2)
        grouper.add_person(p3)

        self.assertEqual(grouper.groups[0].label(), "0-18")
        self.assertEqual(grouper.groups[1].label(), "19-25")
        self.assertEqual(grouper.groups[2].label(), "26+")

        self.assertEqual(len(grouper.groups[0].members), 1)
        self.assertEqual(len(grouper.groups[1].members), 1)
        self.assertEqual(len(grouper.groups[2].members), 1)

        self.assertEqual(grouper.groups[0].members[0].fio, "A")
        self.assertEqual(grouper.groups[1].members[0].fio, "B")
        self.assertEqual(grouper.groups[2].members[0].fio, "C")

    def test_parse_respondent_line(self):
        app = SurveyApp(["18", "25"])

        p = app._parse_respondent_line("Иванов Иван Иванович,30")
        self.assertIsNotNone(p)
        self.assertEqual(p.fio, "Иванов Иван Иванович")
        self.assertEqual(p.age, 30)

        p2 = app._parse_respondent_line("БезЗапятой")
        self.assertIsNone(p2)

        p3 = app._parse_respondent_line(",20")
        self.assertIsNone(p3)

        p4 = app._parse_respondent_line("Иванов,")
        self.assertIsNone(p4)

    def test_integration_example(self):
        input_data = (
            "Кошельков Захар Брониславович,105\n"
            "Дьячков Нисон Иринеевич,88\n"
            "Иванов Варлам Якунович,88\n"
            "Старостин Ростислав Ермолаевич,50\n"
            "Ярилова Розалия Трофимовна,29\n"
            "Соколов Андрей Сергеевич,15\n"
            "Егоров Алан Петрович,7\n"
            "END\n"
        )

        expected_lines = [
            "101+: Кошельков Захар Брониславович (105)",
            "81-100: Дьячков Нисон Иринеевич (88), Иванов Варлам Якунович (88)",
            "46-60: Старостин Ростислав Ермолаевич (50)",
            "26-35: Ярилова Розалия Трофимовна (29)",
            "0-18: Соколов Андрей Сергеевич (15), Егоров Алан Петрович (7)",
        ]

        with patch("sys.stdin", io.StringIO(input_data)), patch("sys.stdout", new_callable=io.StringIO) as out:
            app = SurveyApp(["18", "25", "35", "45", "60", "80", "100"])
            app.run()
            result = out.getvalue().strip().splitlines()

        self.assertEqual(result, expected_lines)

    def test_integration_omit_empty_groups(self):
        input_data = (
            "Соколов Андрей Сергеевич,15\n"
            "END\n"
        )

        with patch("sys.stdin", io.StringIO(input_data)), patch("sys.stdout", new_callable=io.StringIO) as out:
            app = SurveyApp(["18", "25", "35"])
            app.run()
            result = out.getvalue().strip().splitlines()

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0], "0-18: Соколов Андрей Сергеевич (15)")

    def test_no_borders_single_group(self):
        input_data = (
            "A,1\n"
            "B,50\n"
            "END\n"
        )

        with patch("sys.stdin", io.StringIO(input_data)), patch("sys.stdout", new_callable=io.StringIO) as out:
            app = SurveyApp([])
            app.run()
            result = out.getvalue().strip().splitlines()

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0], "0+: B (50), A (1)")


if __name__ == "__main__":
    unittest.main()
