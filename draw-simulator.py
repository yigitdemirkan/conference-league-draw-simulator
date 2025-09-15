import random as rand

# FEATURES TO BE ADDED:
# 1) Infinite loops must be prevented when no valid matchup remains for the last team , bactracking might be a solution.
# 2) Add a home-away assignment mechanism ensuring balanced distribution across adjacenpots.
# 3) Improve modularity and optimize the overall structure for cleaner, more efficient code.


pot1 = {
    "Fiorentina" : ["","","","","",""],
    "AZ Alkmaar" : ["","","","","",""],
    "Shakhtar Donetsk" : ["","","","","",""],
    "Slovan Bratislava" : ["","","","","",""],
    "SK Rapid" : ["","","","","",""],
    "Legia Warszawa" : ["","","","","",""]
}

pot2 = {
    "Sparta Praha" : ["","","","","",""],
    "Dynamo Kyiv" : ["","","","","",""],
    "Crystal Palace" : ["","","","","",""],
    "Lech Poznan" : ["","","","","",""],
    "Rayo Vallecano" : ["","","","","",""],
    "Shamrock Rovers" : ["","","","","",""]
}

pot3 = {
    "Omonoia" : ["","","","","",""],
    "Mainz" : ["","","","","",""],
    "Strasbourg" : ["","","","","",""],
    "Jagiellonia Bialystok" : ["","","","","",""],
    "Celje" : ["","","","","",""],
    "Rijeka" : ["","","","","",""]
}

pot4 = {
    "Zrinjski" : ["","","","","",""],
    "Lincoln Red Imps" : ["","","","","",""],
    "KuPS Kuopio" : ["","","","","",""],
    "AEK Athens" : ["","","","","",""],
    "Aberdeen" : ["","","","","",""],
    "Drita" : ["","","","","",""]
}

pot5 = {
    "Breidablik" : ["","","","","",""],
    "Sigma Olomouc" : ["","","","","",""],
    "Samsunspor" : ["","","","","",""],
    "Rakow" : ["","","","","",""],
    "AEK Larnaca" : ["","","","","",""],
    "Shkendija" : ["","","","","",""]
}

pot6 = {
    "Hacken" : ["","","","","",""],
    "Lausanne-Sport" : ["","","","","",""],
    "Universitatea Craiova" : ["","","","","",""],
    "Hamrun Spartans" : ["","","","","",""],
    "Noah" : ["","","","","",""],
    "Shelbourne" : ["","","","","",""]
}

team_country = {
    # Pot 1
    "Fiorentina": "ITA",
    "AZ Alkmaar": "NED",
    "Shakhtar Donetsk": "UKR",
    "Slovan Bratislava": "SVK",
    "SK Rapid": "AUT",
    "Legia Warszawa": "POL",

    # Pot 2
    "Sparta Praha": "CZE",
    "Dynamo Kyiv": "UKR",
    "Crystal Palace": "ENG",
    "Lech Poznan": "POL",
    "Rayo Vallecano": "ESP",
    "Shamrock Rovers": "IRL",

    # Pot 3
    "Omonoia": "CYP",
    "Mainz": "GER",
    "Strasbourg": "FRA",
    "Jagiellonia Bialystok": "POL",
    "Celje": "SLO",
    "Rijeka": "CRO",

    # Pot 4
    "Zrinjski": "BIH",
    "Lincoln Red Imps": "GIB",
    "KuPS Kuopio": "FIN",
    "AEK Athens": "GRE",
    "Aberdeen": "SCO",
    "Drita": "KOS",

    # Pot 5
    "Breidablik": "ISL",
    "Sigma Olomouc": "CZE",
    "Samsunspor": "TUR",
    "Rakow": "POL",
    "AEK Larnaca": "CYP",
    "Shkendija": "MKD",

    # Pot 6
    "Hacken": "SWE",
    "Lausanne-Sport": "SUI",
    "Universitatea Craiova": "ROU",
    "Hamrun Spartans": "MLT",
    "Noah": "ARM",
    "Shelbourne": "IRL"
}

pots = [pot1, pot2, pot3, pot4, pot5, pot6]

def drawer(draw_pot):
    n = rand.randint(0, 5)
    teams = list(draw_pot.keys())
    return teams[n]

pot_counter = 0
for pot in pots:
    for team in pot:
        pot_counter_2 = pot_counter
        for draw_pot in pots[pot_counter: ]:
            if pot[team][pot_counter_2] == "":
                drawed_team = drawer(draw_pot)
                while(  drawed_team == team or
                        draw_pot[drawed_team][pot_counter] != "" or
                        (team_country[team] == "ESP" and team_country[drawed_team] == "GIB") or
                        (team_country[team] == "GIB" and team_country[drawed_team] == "ESP") or
                        team_country[team] == team_country[drawed_team] or
                        (team_country[team] == "KOS" and team_country[drawed_team] == "BIH") or
                        (team_country[team] == "BIH" and team_country[drawed_team] == "KOS")
                        ):
                  drawed_team = drawer(draw_pot)
                pot[team][pot_counter_2] = drawed_team
                draw_pot[drawed_team][pot_counter] = team
            pot_counter_2 += 1
    pot_counter += 1

for pot in pots:
    for t in pot:
        print(t , ": " , pot[t])


