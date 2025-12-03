from prettyprinter import pprint
from nba_api.stats.endpoints import TeamGameLog
from nba_api.stats.static import teams


def get_recent_games(team_id):
    game_log = TeamGameLog(team_id=team_id)
    df = game_log.get_data_frames()[0]
    return df.head()  # Show the most recent games

nba_teams = teams.get_teams()[:10]
for team in nba_teams:
    PTS = team['PTS']
    NAME = team ['Team_ID']

    print(f"{team['full_name']} recent games:")
    print(f"{team['PTS']} and {team['full_name']}")
    # print(get_recent_games(team['id']))

