"""Build data/profile-index.json: use cases + country layers + objects extracted from the trusted sources.

Run after scripts/extract_sources.py:  python3 scripts/build_index.py
"""
import json
import os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src=json.load(open(os.path.join(ROOT,'data','source-extract.json')))
usecases=[
 dict(id="planned-timetable",title="Planned timetable for journey planning",tier="core",
  summary="Publish lines, routes, stop sequences and scheduled passing times so journey planners can build itineraries.",
  actors=["Public transport authority","Operator","National access point","Journey planner"],
  objects="Authority Operator Network Line Route ScheduledStopPoint PassengerStopAssignment JourneyPattern DestinationDisplay ServiceJourney DayType DayTypeAssignment OperatingPeriod".split(),
  guides=["GetStarted","HowToBuildATimetable"]),
 dict(id="stops-accessibility",title="Stop places, quays and accessibility",tier="core",
  summary="Describe where passengers board and alight, how places connect, and what facilities and parking are available.",
  actors=["Stop register owner","Municipality","National access point","Journey planner"],
  objects="StopPlace Quay TopographicPlace SiteConnection Parking SanitaryEquipment WaitingRoomEquipment".split(),
  guides=["StopInfrastructure"]),
 dict(id="calendar",title="Operating calendar",tier="core",
  summary="Express on which days journeys run, including exceptions such as public holidays.",
  actors=["Operator","Public transport authority","Journey planner"],
  objects="DayType DayTypeAssignment OperatingPeriod OperatingDay".split(),
  guides=["Calendar"]),
 dict(id="interchanges",title="Interchanges and guaranteed connections",tier="core",
  summary="Tell passengers and planners where a connection is planned, held or guaranteed between two journeys.",
  actors=["Operator","Journey planner"],
  objects="Interchange ServiceJourney ScheduledStopPoint SiteConnection".split(),
  guides=["Interchange"]),
 dict(id="passenger-information",title="Passenger information: displays and notices",tier="core",
  summary="Front texts on vehicles, line grouping and notices that should follow the journey into passenger channels.",
  actors=["Operator","Public transport authority","Information channel owner"],
  objects="DestinationDisplay Notice Line GroupOfLines Network".split(),
  guides=["PassengerInformation"]),
 dict(id="flexible-services",title="Flexible and on-demand services",tier="core",
  summary="Describe demand-responsive and flexible services so they can appear next to scheduled services.",
  actors=["Public transport authority","Operator","Journey planner"],
  objects="FlexibleServiceProperties Line ServiceJourney".split(),
  guides=[]),
 dict(id="realtime-linking",title="Linking planned data to real-time (SIRI)",tier="core",
  summary="Make planned objects referable from SIRI ET, VM and SX so real-time and disruption messages land on the right journey and quay.",
  actors=["Operator","Real-time system owner","Journey planner"],
  objects="ServiceJourney DatedServiceJourney JourneyPattern OperatingDay Quay".split(),
  guides=[]),
 dict(id="replacement-planning",title="Dated journeys and replacement services",tier="extended",
  summary="Day-specific journeys, reinforcements and replacements (for example buses replacing trains).",
  actors=["Operator","Infrastructure manager","Journey planner"],
  objects="DatedServiceJourney OperatingDay ServiceJourney".split(),
  guides=[]),
 dict(id="vehicle-scheduling",title="Vehicle scheduling and blocks",tier="extended",
  summary="Link journeys to the vehicles and blocks that run them, including positioning runs.",
  actors=["Operator","Public transport authority"],
  objects="TrainBlock Vehicle VehicleType ServiceJourney".split(),
  guides=["VehicleScheduling"]),
 dict(id="rolling-stock",title="Train composition and seating",tier="extended",
  summary="Describe train formations, carriages and seating so capacity and seat reservations can be shown.",
  actors=["Railway undertaking","Operator","Booking system"],
  objects="Train CompoundTrain TrainNumber VehicleType".split(),
  guides=["RollingStock"]),
]
countries=[
 dict(id="nordic",label="Nordic profile",codes="NO · SE · FI · DK",status="mapped",
  source="https://github.com/entur/nordic-netex-documentation",
  note="Mapping generated from the Nordic NeTEx documentation and ontology (profile scope, element cardinalities, examples)."),
 dict(id="fr",label="France",codes="FR",status="link",source="https://normes.transport.data.gouv.fr/",
  note="National documentation exists. Mapping to the use cases not added yet."),
 dict(id="be",label="Belgium",codes="BE",status="pending",note="Mapping not added yet."),
 dict(id="nl",label="Netherlands",codes="NL",status="pending",note="Mapping not added yet."),
 dict(id="es",label="Spain",codes="ES",status="pending",note="Mapping not added yet."),
 dict(id="at",label="Austria",codes="AT",status="pending",note="Mapping not added yet."),
 dict(id="ch",label="Switzerland",codes="CH",status="pending",note="Building a new profile now. Candidate to join the shared documentation as its first new country layer."),
]
used=set(o for u in usecases for o in u['objects'])
objs={k:v for k,v in src['objects'].items() if k in used}
missing=used-set(objs); print("missing",missing)
for u in usecases: u['guides']=[g for g in u['guides'] if g in src['guides']]
idx=dict(version="0.1-demo",generated="2026-11-27",
 sources=dict(netex="https://github.com/TransmodelEcosystem/NeTEx",nordicDoc="https://github.com/entur/nordic-netex-documentation",nordicOntology="https://github.com/entur/nordic-netex-ontology"),
 usecases=usecases,countries=countries,objects=objs,guides=src['guides'])
json.dump(idx,open(os.path.join(ROOT,'data','profile-index.json'),'w'),ensure_ascii=False)
import os;print(os.path.getsize(os.path.join(ROOT,'data','profile-index.json')))
