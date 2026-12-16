# Part Three: Debugging

def process_team_scores(scores_list):
    total_score = 0
    passed_members = []
    count = 0

    try:
        for score in scores_list:

            try:
                score = float(score)
                total_score += score
                count += 1

                if score >= 50:
                    passed_members.append(score)

            except (ValueError, TypeError):
                continue

        if count == 0:
            return 0, []

        average = total_score / count

        return average, passed_members

    except TypeError:
        return 0, []


# Test 1
sample_scores = [45, 50, 75, 90, 60]

avg, passed = process_team_scores(sample_scores)

print("Average:", avg)
print("Passed:", passed)


# Test 2: Empty list
empty_scores = []

avg, passed = process_team_scores(empty_scores)

print("Average:", avg)
print("Passed:", passed)


# Test 3: Invalid values
mixed_scores = [80, "Absent", 40, 90]

avg, passed = process_team_scores(mixed_scores)

print("Average:", avg)
print("Passed:", passed)