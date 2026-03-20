import pandas as pd

def create_features(matches, deliveries):

    # Wicket indicator
    deliveries['is_wicket'] = deliveries['player_dismissed'].notna().astype(int)

    # Current score per innings
    deliveries['current_score'] = deliveries.groupby(
        ['match_id','inning']
    )['total_runs'].cumsum()

    # Balls bowled
    deliveries['balls_bowled'] = (deliveries['over'] - 1) * 6 + deliveries['ball']
    deliveries['balls_remaining'] = 120 - deliveries['balls_bowled']

    # Wickets fallen
    deliveries['wickets'] = deliveries.groupby(
        ['match_id','inning']
    )['is_wicket'].cumsum()

    # First innings total (target)
    first_innings = deliveries[deliveries['inning'] == 1] \
        .groupby('match_id')['total_runs'].sum().reset_index()

    first_innings.rename(columns={'total_runs': 'target'}, inplace=True)

    deliveries = deliveries.merge(first_innings, on='match_id', how='left')

    # Runs required
    deliveries['runs_required'] = deliveries['target'] - deliveries['current_score']

    # Run rates
    deliveries['current_rr'] = deliveries['current_score'] / (
        deliveries['balls_bowled']/6 + 0.01
    )

    deliveries['required_rr'] = deliveries['runs_required'] / (
        deliveries['balls_remaining']/6 + 0.01
    )

    # Phase
    deliveries['phase'] = deliveries['over'].apply(
        lambda x: 0 if x<=6 else (1 if x<=15 else 2)
    )

    # Merge winner
    deliveries = deliveries.merge(
        matches[['id','winner']],
        left_on='match_id',
        right_on='id',
        how='left'
    )

    deliveries['batting_team_won'] = (
        deliveries['batting_team'] == deliveries['winner']
    ).astype(int)

    return deliveries