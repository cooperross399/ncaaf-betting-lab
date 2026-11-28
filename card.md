# NCAAF card — 2026-11-28

**10 market(s) are allowlisted**: `alternate_spread`, `alternate_team_total`, `alternate_total_points`, `moneyline`, `moneyline_h1`, `spread`, `spread_h1`, `team_total`, `total_points`, `total_points_h1`. The approval records an owner's decision, not a measurement.

Shapes fitted on 3,864 finished FBS-vs-FBS games, 2021-2025: 9 of 10 spread buckets and 6 of 6 total buckets carry enough games. Below the floor, so fixtures there get no opinion: spread -60 to -24 (56 games).

## Slate (53 game(s) staged)

Arizona State Sun Devils @ Arizona Wildcats, Army Black Knights @ Rice Owls, Auburn Tigers @ Alabama Crimson Tide, Baylor Bears @ Houston Cougars, Boise State Broncos @ Colorado State Rams, Boston College Eagles @ Miami Hurricanes, Central Michigan Chippewas @ Ball State Cardinals, Cincinnati Bearcats @ BYU Cougars, Coastal Carolina Chanticleers @ James Madison Dukes, Duke Blue Devils @ Wake Forest Demon Deacons, Florida Atlantic Owls @ East Carolina Pirates, Georgia Tech Yellow Jackets @ Georgia Bulldogs, Illinois Fighting Illini @ Northwestern Wildcats, Jacksonville State Gamecocks @ Delaware Blue Hens, Kansas Jayhawks @ Oklahoma State Cowboys, Kansas State Wildcats @ Iowa State Cyclones, Kennesaw State Owls @ Western Kentucky Hilltoppers, LSU Tigers @ Arkansas Razorbacks, Liberty Flames @ Missouri State Bears, Louisiana Ragin Cajuns @ Georgia State Panthers, Louisiana Tech Bulldogs @ Georgia Southern Eagles, Louisville Cardinals @ Kentucky Wildcats, Marshall Thundering Herd @ UL Monroe Warhawks, Michigan State Spartans @ Rutgers Scarlet Knights, Michigan Wolverines @ Ohio State Buckeyes, NC State Wolfpack @ North Carolina Tar Heels, Navy Midshipmen @ Charlotte 49ers, Nevada Wolf Pack @ UNLV Rebels, New Mexico State Aggies @ Middle Tennessee Blue Raiders, Notre Dame Fighting Irish @ Syracuse Orange, Oklahoma Sooners @ Missouri Tigers, Oregon State Beavers @ Fresno State Bulldogs, Penn State Nittany Lions @ Maryland Terrapins, Pittsburgh Panthers @ California Golden Bears, Purdue Boilermakers @ Indiana Hoosiers, SMU Mustangs @ Stanford Cardinal, Sacramento State Hornets @ Hawaii Rainbow Warriors, Sam Houston State Bearkats @ Florida International Panthers, San Diego State Aztecs @ Washington State Cougars, South Carolina Gamecocks @ Clemson Tigers, Southern Mississippi Golden Eagles @ Old Dominion Monarchs, Tennessee Volunteers @ Vanderbilt Commodores, Texas State Bobcats @ Utah State Aggies, Troy Trojans @ Arkansas State Red Wolves, Tulane Green Wave @ South Florida Bulls, UAB Blazers @ North Texas Mean Green, UCF Knights @ Colorado Buffaloes, UConn Huskies @ Wyoming Cowboys, UMass Minutemen @ Bowling Green Falcons, USC Trojans @ UCLA Bruins, UTEP Miners @ Northern Illinois Huskies, Virginia Cavaliers @ Virginia Tech Hokies, Washington Huskies @ Oregon Ducks

## Selections

**Every selection below has no demonstrated edge.** Each cleared the card's bars, which is not a prediction. The markets are allowlisted by an owner's decision rather than by a measurement: no priced test of this model against college prices exists, and every result this lab has measured is a null.

**Bet down to** is the worst price at which a pick still clears the card's 6% edge bar, never worse than -160. Below it, the pick is no longer a selection.

| Game | Market | Selection | Line | Price | Book | Model | Edge | Bet down to |
|:-----|:-------|:----------|-----:|------:|:-----|------:|-----:|------------:|
| Navy Midshipmen @ Charlotte 49ers | `alternate_spread` | home | +9.5 | +186 | fanduel | 41.0% | +6.0% | +186 |

The spread, the total and any ladder rung on one game are one afternoon seen several ways. They are never staked as independent, and their edges are never summed.

**One side per game.** 2 selection(s) also cleared the bars on the other side of 1 game(s) (Florida Atlantic Owls @ East Carolina Pirates) and were dropped. The side kept is the one whose best price sits furthest from the model, which is not a forecast of who wins: the model's centre is the market's own line.

**Edge floor.** 44 selection(s) on the kept side cleared 3.5% but not 6%, and were not selected: the card selects only edges strictly above 6%.

## The accounting identity

`priced 78,395 = no_opinion 17,994 + unrated_opponent 0 + kickoff_tbd 0 + unresolved 0 + unparseable 0 + opinions 60,401 — reconciles.`

- 13606 x `alternate_team_total`: a team total needs the joint distribution of margin and total, which this lab has not measured
- 844 x `team_total`: a team total needs the joint distribution of margin and total, which this lab has not measured
- 816 x `spread_h1`: first-half markets have no model, and no in-season half-time score source exists to settle them (`docs/build_order.md`, 1.2)
- 816 x `total_points_h1`: first-half markets have no model, and no in-season half-time score source exists to settle them (`docs/build_order.md`, 1.2)
- 808 x `moneyline_h1`: first-half markets have no model, and no in-season half-time score source exists to settle them (`docs/build_order.md`, 1.2)
- 560 x no margin shape: 'no margin shape for spread bucket (-60.0, -24.0)'
- 544 x no margin shape: an implied margin of +35.5 is beyond 35 points, where the shape is too thin to tilt honestly

## Forward evidence

60,401 opinion(s) frozen for 2026-11-28; 460,845 row(s) in the settled ledger. Frozen before kickoff, settled after, never repriced.

## Form and quarterbacks — context, not an opinion

Refitted this run from every finished FBS-vs-FBS game, recent games weighing most. **These numbers do not move any probability above**: measured on 2022-2025 they added nothing to the closing or opening line (`data/outputs/nightly_form.md`), so they are a description of how teams are playing, not an edge.

Form rating fitted on 4,559 games through 2026-11-28 15:15 UTC; home field +3.1 points.
Quarterback reads come from cfbfastR's play-level file, which runs through 2026-11-22. **No free source names the coming game's starter**, and no league-wide college injury feed exists; a change flag means a different quarterback took most of the dropbacks last time out.

| Game | Market home margin | Form home margin | Form − market | Home QB | Away QB |
|:---|---:|---:|---:|:---|:---|
| Arizona State @ Arizona | +9.5 | +9.3 | -0.2 | same (Noah Fifita) | **changed last game** (Jake Fette) |
| Army @ Rice | -4.5 | -3.1 | +1.4 | **changed last game** (Gael Ochoa) | same (Cale Hellums) |
| Auburn @ Alabama | +14.5 | +10.9 | -3.6 | **changed last game** (Austin Mack) | **changed last game** (Tristan Ti'a) |
| Baylor @ Houston | +3.5 | +3.4 | -0.1 | **changed last game** (Keisean Henderson) | same (D.J. Lagway) |
| Boise State @ Colorado State | -21.5 | -12.1 | +9.4 | same (Hauss Hejny) | same (Maddux Madsen) |
| Boston College @ Miami | +24.5 | +15.4 | -9.1 | same (Darian Mensah) | same (Mason McKenzie) |
| Central Michigan @ Ball State | -3.5 | -2.9 | +0.6 | same (Keldric Luster) | same (Jadyn Glasser) |
| Cincinnati @ BYU | +17.0 | +12.0 | -5.0 | same (Bear Bachmeier) | same (JC French) |
| Coastal Carolina @ James Madison | +17.0 | +10.7 | -6.3 | **changed last game** (JC Evans) | same (Deuce Bailey) |
| Duke @ Wake Forest | +14.5 | +10.8 | -3.7 | same (Giovanni Lopez) | same (Walker Eget) |
| Florida Atlantic @ East Carolina | +2.5 | +1.2 | -1.3 | same (Emory Williams) | same (Caden Veltkamp) |
| Georgia Tech @ Georgia | +35.5 | +23.5 | -12.0 | same (Gunner Stockton) | same (Alberto Mendoza) |
| Illinois @ Northwestern | +5.0 | +6.1 | +1.1 | **changed last game** (Nicco Marchiol) | same (Katin Houser) |
| Jacksonville State @ Delaware | +3.0 | +3.0 | -0.0 | same (Nick Minicucci) | same (Caden Creel) |
| Kansas @ Oklahoma State | +6.0 | +5.9 | -0.1 | same (Drew Mestemaker) | same (Isaiah Marshall) |
| Kansas State @ Iowa State | +5.0 | +5.3 | +0.3 | same (Jaylen Raynor) | **changed last game** (Dillon Duff) |
| Kennesaw State @ Western Kentucky | -3.5 | -1.1 | +2.4 | same (Brock Glenn) | **changed last game** (Landon Varnes) |
| LSU @ Arkansas | -14.5 | -3.7 | +10.8 | same (KJ Jackson) | same (Sam Leavitt) |
| Liberty @ Missouri State | -18.5 | -10.6 | +7.9 | same (Henry Belin IV) | same (Deshawn Purdie) |
| Louisiana @ Georgia State | -4.5 | -2.2 | +2.3 | **changed last game** (Ayden Pereira) | same (D'Wayne' Winfield) |
| Louisiana Tech @ Georgia Southern | +1.5 | +1.5 | +0.0 | same (Max Johnson) | same (Blake Baker) |
| Louisville @ Kentucky | -3.0 | -6.9 | -3.9 | same (Kenny Minchey) | same (Lincoln Kienholz) |
| Marshall @ UL Monroe | -6.5 | -0.9 | +5.6 | **changed last game** (Austin Carlisle) | no read |
| Massachusetts @ Bowling Green | +3.0 | +5.1 | +2.1 | **changed last game** (Austin Novosad) | **changed last game** (Logan Inagawa) |
| Michigan @ Ohio State | +10.0 | +10.3 | +0.3 | **changed last game** (Luke Fahey) | same (Bryce Underwood) |
| Michigan State @ Rutgers | -2.5 | -0.3 | +2.2 | same (AJ Surace) | **changed last game** (Kayd Coffman) |
| NC State @ North Carolina | +5.5 | +5.6 | +0.1 | **changed last game** (Travis Burgess) | same (CJ Bailey) |
| Navy @ Charlotte | -16.5 | -5.6 | +10.9 | same (Conner Harrell) | same (Jackson Gutierrez) |
| Nevada @ UNLV | +5.5 | +5.1 | -0.4 | same (Jackson Arnold) | same (AJ Bianco) |
| New Mexico State @ Middle Tennessee | +3.0 | +7.8 | +4.8 | same (Roman Gagliano) | same (Trey Hedden) |
| Notre Dame @ Syracuse | -25.5 | -11.2 | +14.3 | **changed last game** (Malachi Nelson) | same (C.J. Carr) |
| Oklahoma @ Missouri | +1.8 | +2.6 | +0.8 | same (Austin Simmons) | same (John Mateer) |
| Oregon State @ Fresno State | +2.5 | +4.0 | +1.5 | same (Jayden Mandal) | **changed last game** (Maalik Murphy) |
| Penn State @ Maryland | -7.5 | -4.2 | +3.3 | same (Malik Washington) | same (Rocco Becht) |
| Pittsburgh @ California | -9.5 | -4.8 | +4.7 | same (Jaron-Keawe Sagapolutele) | **changed last game** (Holden Geriner) |
| Purdue @ Indiana | +24.0 | +15.6 | -8.4 | **changed last game** (Grant Wilson) | same (Ryan Browne) |
| SMU @ Stanford | -7.5 | +0.3 | +7.8 | same (Davis Warren) | same (Kevin Jennings) |
| Sacramento State @ Hawai'i | +13.5 | +10.0 | -3.5 | same (Micah Alejado) | **changed last game** (Brian Salazar) |
| Sam Houston @ Florida International | +11.5 | +11.3 | -0.2 | same (J.J. Kohl) | **changed last game** (Mason Holtzclaw) |
| San Diego State @ Washington State | +3.0 | -1.0 | -4.0 | **changed last game** (Owen Eshelman) | **changed last game** (Stone Saunders) |
| South Carolina @ Clemson | -7.0 | +4.9 | +11.9 | **changed last game** (Trent Pearman) | same (Lanorris Sellers) |
| Southern Miss @ Old Dominion | +5.5 | +6.4 | +0.9 | **changed last game** (Jaxon Potter) | **changed last game** (John White) |
| Tennessee @ Vanderbilt | -13.5 | -10.0 | +3.5 | same (Jared Curtis) | same (George MacIntyre) |
| Texas State @ Utah State | -7.2 | -4.3 | +2.9 | **changed last game** (McCae Hillstead) | same (Brad Jackson) |
| Troy @ Arkansas State | +3.5 | +5.5 | +2.0 | same (Trey Owens) | same (Will Crowder) |
| Tulane @ South Florida | +7.0 | +5.8 | -1.2 | no read | same (Trace Johnson) |
| UAB @ North Texas | +2.5 | +6.9 | +4.4 | **changed last game** (Chris Jimerson Jr.) | same (Ryder Burton) |
| UCF @ Colorado | +2.5 | -0.4 | -2.9 | same (Isaac Wilson) | **changed last game** (Alonza Barnett) |
| UConn @ Wyoming | -3.5 | +1.9 | +5.4 | **changed last game** (Landon Sims) | same (Kalieb Osborne) |
| USC @ UCLA | -4.5 | +6.6 | +11.1 | same (Ty Dieffenbach) | same (Jayden Maiava) |
| UTEP @ Northern Illinois | +5.5 | +5.3 | -0.2 | same (Taron Dickens) | **changed last game** (Raymond Moore III) |
| Virginia @ Virginia Tech | +2.5 | -1.4 | -3.9 | same (Ethan Grunkemeyer) | same (Beau Pribula) |
| Washington @ Oregon | +13.5 | +9.2 | -4.3 | same (Dylan Raiola) | same (Demond Williams Jr.) |
