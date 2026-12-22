# Linked GTFS specification

| namespace prefix | URI |
|----:|:----|
| gtfs: |`http://vocab.gtfs.org/terms#` |
| dct:| `http://purl.org/dc/terms/` |
| dcat:| `http://www.w3.org/ns/dcat#`|
| xsd:| `http://www.w3.org/2001/XMLSchema#`|
| rdfs:| `http://www.w3.org/2000/01/rdf-schema#`|
| foaf:| `http://xmlns.com/foaf/0.1/`|
| schema:| `http://schema.org/`|
| geo:| `http://www.w3.org/2003/01/geo/wgs84_pos#` |

### [gtfs:Feed](http://vocab.gtfs.org/terms#Feed)

An instance of a [gtfs:Feed](http://vocab.gtfs.org/terms#Feed) is a linked GTFS feed that complies to this specification. The mandatory and recommended properties are there to provide meta-data to the feed.

_Recommended properties_:
 * [gtfs:title](http://vocab.gtfs.org/terms#title) - Give a short title to the feed
 * [gtfs:issued](http://vocab.gtfs.org/terms#issued) (xsd:date) - when was it issued
 * [gtfs:modified](http://vocab.gtfs.org/terms#modified) (xsd:date) - when was it modified
 * [gtfs:contactPoint](http://vocab.gtfs.org/terms#contactPoint) - who to contact in case of an error
 * [gtfs:startDate](http://vocab.gtfs.org/terms#startDate) - the first date the feed applies to (xsd:date)
 * [gtfs:endDate](http://vocab.gtfs.org/terms#endDate) - the last date the feed applies to, which is included (xsd:date)
 * [gtfs:spatial](http://vocab.gtfs.org/terms#spatial) - what region does it apply to. E.g., <http://www.geonames.org/6695072>
 * [gtfs:publisher](http://vocab.gtfs.org/terms#publisher) - a link to the data publisher, which has a [gtfs:name](http://vocab.gtfs.org/terms#name) and a [gtfs:url](http://vocab.gtfs.org/terms#url)
 * [gtfs:accrualPeriodicity](http://vocab.gtfs.org/terms#accrualPeriodicity) - how fast does the data change
 * [gtfs:language](http://vocab.gtfs.org/terms#language) - the main language used by the feed
 * [gtfs:distribution](http://vocab.gtfs.org/terms#distribution) - e.g., link to the zip or link to the Linked Data interface
 * [gtfs:version](http://vocab.gtfs.org/terms#version) - the version number
 * [gtfs:contactUrl](http://vocab.gtfs.org/terms#contactUrl) - a URL for technical contact about the dataset and its publishing practices, such as a web-form or support desk. This is not a customer service contact. For example, `"https://example.org/contact"^^xsd:anyURI`. (xsd:anyURI)
 * [gtfs:defaultLanguage](http://vocab.gtfs.org/terms#defaultLanguage) - the language to use when the data consumer doesn't know the language of the rider, often English (en) (xsd:string)
 * [gtfs:contactEmail](http://vocab.gtfs.org/terms#contactEmail) - an email address for technical contact about the dataset. This is not a customer service contact. (xsd:string)
 * [gtfs:attribution](http://vocab.gtfs.org/terms#attribution) - links to an [gtfs:Attribution](http://vocab.gtfs.org/terms#Attribution) that applies to the feed, or to a part of it
 * [gtfs:license](http://vocab.gtfs.org/terms#license) - the license that applies to the feed. For a license in the [SPDX License List](https://spdx.org/licenses/), use its URL, such as `https://spdx.org/licenses/CC-BY-4.0`.
 * [gtfs:licenseRule](http://vocab.gtfs.org/terms#licenseRule) - links to a [gtfs:LicenseRule](http://vocab.gtfs.org/terms#LicenseRule), when a different license applies to a part of the feed

### [gtfs:LicenseRule](http://vocab.gtfs.org/terms#LicenseRule)

States which license applies to the data from a specific GTFS file. This takes precedence over the [gtfs:license](http://vocab.gtfs.org/terms#license) of the feed.

_Mandatory properties_:
 * [gtfs:licensedTable](http://vocab.gtfs.org/terms#licensedTable) - the name of the GTFS file without its extension, such as "shapes" (xsd:string)
 * [gtfs:license](http://vocab.gtfs.org/terms#license) - the license that applies

### [gtfs:Agency](http://vocab.gtfs.org/terms#Agency)

A [gtfs:Agency](http://vocab.gtfs.org/terms#Agency) operates a certain schedule based transport mode.

_Mandatory properties_:
 * [gtfs:name](http://vocab.gtfs.org/terms#name) - a name for the agency
 * [gtfs:url](http://vocab.gtfs.org/terms#url) - a webpage for the agency
 * [gtfs:timeZone](http://vocab.gtfs.org/terms#timeZone) - a timezone as a string (e.g., Europe/Brussels or America/Los_Angeles)

_Recommended properties_:
 * [gtfs:language](http://vocab.gtfs.org/terms#language) - the main language of the agency
 * [gtfs:phone](http://vocab.gtfs.org/terms#phone) - a single voice telephone number for the specified agency
 * [gtfs:fareUrl](http://vocab.gtfs.org/terms#fareUrl) - the URL of a web page that allows a rider to purchase tickets or other fare instruments for that agency online.
 * [gtfs:email](http://vocab.gtfs.org/terms#email) - the email address of the customer service department
 * [gtfs:cemvSupport](http://vocab.gtfs.org/terms#cemvSupport) - whether riders can use a contactless EMV (Europay, Mastercard and Visa) card or mobile device as fare media on all services of this agency. Leave this out when there is no information. (xsd:boolean)

### [gtfs:Location](http://vocab.gtfs.org/terms#Location)

A [gtfs:Location](http://vocab.gtfs.org/terms#Location) is a geographical point that has a latitude and a longitude. It is the superclass of [gtfs:Stop](http://vocab.gtfs.org/terms#Stop), [gtfs:Station](http://vocab.gtfs.org/terms#Station), [gtfs:Platform](http://vocab.gtfs.org/terms#Platform), [gtfs:StationEntrance](http://vocab.gtfs.org/terms#StationEntrance), [gtfs:GenericNode](http://vocab.gtfs.org/terms#GenericNode), [gtfs:BoardingArea](http://vocab.gtfs.org/terms#BoardingArea) and [gtfs:Zone](http://vocab.gtfs.org/terms#Zone).

_Optional properties_:
 * [gtfs:code](http://vocab.gtfs.org/terms#code) - short text or a number that identifies the location for riders, as used in phone-based transit information systems or printed on signage. Leave this out for locations without a code presented to riders. (xsd:string)
 * [gtfs:level](http://vocab.gtfs.org/terms#level) - the [gtfs:Level](http://vocab.gtfs.org/terms#Level) the location is on
 * [gtfs:timeZone](http://vocab.gtfs.org/terms#timeZone) - timezone of the location
 * [gtfs:textToSpeechName](http://vocab.gtfs.org/terms#textToSpeechName) - readable version of the gtfs:name, for use in text-to-speech (xsd:string)
 * [gtfs:area](http://vocab.gtfs.org/terms#area) - links a stop, platform or station to an [gtfs:Area](http://vocab.gtfs.org/terms#Area). Can be used multiple times.

### [gtfs:Stop](http://vocab.gtfs.org/terms#Stop)

A [gtfs:Stop](http://vocab.gtfs.org/terms#Stop) is a physical location where a vehicle stops or leaves. Multiple routes may use the same stop. It is a subclass of [gtfs:Location](http://vocab.gtfs.org/terms#Location).

_Mandatory properties_:
 * [gtfs:name](http://vocab.gtfs.org/terms#name) - The name of the stop
 * [gtfs:longitude](http://vocab.gtfs.org/terms#longitude), [gtfs:latitude](http://vocab.gtfs.org/terms#latitude) - longitude and latitude in WGS84

_Optional properties_:
 * [gtfs:identifier](http://vocab.gtfs.org/terms#identifier) - original local identifier within the GTFS ZIP file
 * [gtfs:code](http://vocab.gtfs.org/terms#code) - a "code": short text or a number that uniquely identifies the stop for passengers. They are often used in phone-based transit information systems or printed on stop signage to make it easier for riders to get a stop schedule or real-time arrival information for a particular stop.
 * [gtfs:description](http://vocab.gtfs.org/terms#description) - quality information (sic) describing a stop
 * [gtfs:zone](http://vocab.gtfs.org/terms#zone) - defines the fare zone. Zones are required if you want to provide fare information using a [gtfs:FareClass](http://vocab.gtfs.org/terms#FareClass).
 * [gtfs:url](http://vocab.gtfs.org/terms#url) - a page of the stop with more information
 * [gtfs:timeZone](http://vocab.gtfs.org/terms#timeZone) - timezone the stop is in (if different from the [gtfs:Agency](http://vocab.gtfs.org/terms#Agency))
 * [gtfs:parentStation](http://vocab.gtfs.org/terms#parentStation) - If this stop is part of a station, add a link to the station
 * [gtfs:wheelchairAccessible](http://vocab.gtfs.org/terms#wheelchairAccessible) - a wheelchair accessibility type
 * [gtfs:directStreetAccess](http://vocab.gtfs.org/terms#directStreetAccess) - when this is part of a station: whether it can be accessed directly from the street (true), or only through the station and its entrances and pathways (false). Leave this out when the access is undefined. (xsd:boolean)

### [gtfs:Station](http://vocab.gtfs.org/terms#Station)

A [gtfs:Station](http://vocab.gtfs.org/terms#Station) is a physical structure or area that contains 1 or more instances of [gtfs:Stop](http://vocab.gtfs.org/terms#Stop) or [gtfs:Platform](http://vocab.gtfs.org/terms#Platform). It is a subclass of [gtfs:Location](http://vocab.gtfs.org/terms#Location).

_Mandatory properties_:
 * [gtfs:name](http://vocab.gtfs.org/terms#name) - The name of the station
 * [gtfs:longitude](http://vocab.gtfs.org/terms#longitude), [gtfs:latitude](http://vocab.gtfs.org/terms#latitude) - longitude and latitude in WGS84

_Optional properties_:
 * [gtfs:identifier](http://vocab.gtfs.org/terms#identifier) - original local identifier within the GTFS ZIP file
 * [gtfs:code](http://vocab.gtfs.org/terms#code) - a "code": short text or a number that uniquely identifies the station for passengers. They are often used in phone-based transit information systems or printed on stop signage to make it easier for riders to get a stop schedule or real-time arrival information for a particular station.
 * [gtfs:description](http://vocab.gtfs.org/terms#description) - quality information (sic) describing a station
 * [gtfs:url](http://vocab.gtfs.org/terms#url) - a page of the station with more information
 * [gtfs:timeZone](http://vocab.gtfs.org/terms#timeZone) - timezone the stop is in (if different from the [gtfs:Agency](http://vocab.gtfs.org/terms#Agency))
 * [gtfs:wheelchairAccessible](http://vocab.gtfs.org/terms#wheelchairAccessible) - a wheelchair accessibility type

### Locations within a station

These classes are all subclasses of [gtfs:Location](http://vocab.gtfs.org/terms#Location).

#### [gtfs:Platform](http://vocab.gtfs.org/terms#Platform)

A stop existing inside a station.

_Optional properties_:
 * [gtfs:parentStation](http://vocab.gtfs.org/terms#parentStation) - the [gtfs:Station](http://vocab.gtfs.org/terms#Station) this location belongs to
 * [gtfs:platformCode](http://vocab.gtfs.org/terms#platformCode) - only the platform identifier (e.g., "G" or "3"), without words like "platform" or "track", so that it can be localized more easily (xsd:string)
 * [gtfs:directStreetAccess](http://vocab.gtfs.org/terms#directStreetAccess) - when this is part of a station: whether it can be accessed directly from the street (true), or only through the station and its entrances and pathways (false). Leave this out when the access is undefined. (xsd:boolean)

#### [gtfs:StationEntrance](http://vocab.gtfs.org/terms#StationEntrance)

A location where passengers can enter or exit a station from the street. If an entrance belongs to multiple stations, pathways can link it to each of them, but the data provider must pick one of them as parent.

_Mandatory properties_:
 * [gtfs:parentStation](http://vocab.gtfs.org/terms#parentStation) - the [gtfs:Station](http://vocab.gtfs.org/terms#Station) this location belongs to

#### [gtfs:GenericNode](http://vocab.gtfs.org/terms#GenericNode)

A location within a station, not matching any other location type, which can be used to link together pathways.

_Mandatory properties_:
 * [gtfs:parentStation](http://vocab.gtfs.org/terms#parentStation) - the [gtfs:Station](http://vocab.gtfs.org/terms#Station) this location belongs to

#### [gtfs:BoardingArea](http://vocab.gtfs.org/terms#BoardingArea)

A specific location on a platform, where passengers can board and/or alight vehicles.

_Mandatory properties_:
 * [gtfs:parentStation](http://vocab.gtfs.org/terms#parentStation) - the [gtfs:Platform](http://vocab.gtfs.org/terms#Platform) this boarding area belongs to

### [gtfs:Level](http://vocab.gtfs.org/terms#Level)

A level of a station, such as the mezzanine or the platform level. It is mostly useful in conjunction with [gtfs:Pathway](http://vocab.gtfs.org/terms#Pathway).

_Mandatory properties_:
 * [gtfs:index](http://vocab.gtfs.org/terms#index) - the position of this level relative to other levels: levels with a higher index are located above levels with a lower index. Ground level has index 0, levels below ground have a negative index. (xsd:float)

_Optional properties_:
 * [gtfs:name](http://vocab.gtfs.org/terms#name) - name of the level as seen by riders, such as "Mezzanine"

### [gtfs:Pathway](http://vocab.gtfs.org/terms#Pathway)

A [gtfs:Pathway](http://vocab.gtfs.org/terms#Pathway) links together locations within stations.

_Mandatory properties_:
 * [gtfs:originStop](http://vocab.gtfs.org/terms#originStop) - the [gtfs:Location](http://vocab.gtfs.org/terms#Location) where the pathway starts
 * [gtfs:destinationStop](http://vocab.gtfs.org/terms#destinationStop) - the [gtfs:Location](http://vocab.gtfs.org/terms#Location) where the pathway ends
 * [gtfs:pathwayMode](http://vocab.gtfs.org/terms#pathwayMode) - the type of pathway, see below
 * [gtfs:bidirectional](http://vocab.gtfs.org/terms#bidirectional) - true: the pathway can be used in both directions. false: it can only be used from the gtfs:originStop to the gtfs:destinationStop. (xsd:boolean)

_Optional properties_:
 * [gtfs:length](http://vocab.gtfs.org/terms#length) - horizontal length of the pathway in meters (xsd:float)
 * [gtfs:traversalTime](http://vocab.gtfs.org/terms#traversalTime) - average time in seconds needed to walk through the pathway from origin to destination (xsd:positiveInteger)
 * [gtfs:stairCount](http://vocab.gtfs.org/terms#stairCount) - number of stairs of the pathway. When unknown, 1 floor can be approximated as 15 stairs. (xsd:integer)
 * [gtfs:maxSlope](http://vocab.gtfs.org/terms#maxSlope) - maximum slope ratio of the pathway: positive for upwards, negative for downwards, 0 for no slope (xsd:float)
 * [gtfs:minWidth](http://vocab.gtfs.org/terms#minWidth) - minimum width of the pathway in meters. Highly recommended if the minimum width is less than 1 meter. (xsd:float)
 * [gtfs:signpostedAs](http://vocab.gtfs.org/terms#signpostedAs) - text from physical signage visible to riders, exactly as printed on the signs and not translated (xsd:string)
 * [gtfs:reversedSignpostedAs](http://vocab.gtfs.org/terms#reversedSignpostedAs) - same as gtfs:signpostedAs, but when the pathway is used from destination to origin (xsd:string)

7 instances of [gtfs:PathwayMode](http://vocab.gtfs.org/terms#PathwayMode) are defined:
 * [gtfs:Walkway](http://vocab.gtfs.org/terms#Walkway)
 * [gtfs:Stairs](http://vocab.gtfs.org/terms#Stairs)
 * [gtfs:MovingSidewalk](http://vocab.gtfs.org/terms#MovingSidewalk) - moving sidewalk or travelator
 * [gtfs:Escalator](http://vocab.gtfs.org/terms#Escalator)
 * [gtfs:Elevator](http://vocab.gtfs.org/terms#Elevator)
 * [gtfs:FareGate](http://vocab.gtfs.org/terms#FareGate) - crosses into an area of the station where proof of payment is required, or separates different payment areas within the same station
 * [gtfs:ExitGate](http://vocab.gtfs.org/terms#ExitGate) - exits an area where proof of payment is required into an area where it is no longer required

### Wheelchair accessibility

4 URIs are defined:
 * [gtfs:WheelchairBoardingStatus](http://vocab.gtfs.org/terms#WheelchairBoardingStatus) - a type for accessibility statuses
 * [gtfs:CheckParentStation](http://vocab.gtfs.org/terms#CheckParentStation) - the accessibility is that of the parent station. Not for trips: leave gtfs:wheelchairAccessible out when there is no information.
 * [gtfs:WheelchairAccessible](http://vocab.gtfs.org/terms#WheelchairAccessible)
 * [gtfs:NotWheelchairAccessible](http://vocab.gtfs.org/terms#NotWheelchairAccessible)

### [gtfs:Route](http://vocab.gtfs.org/terms#Route)

A [gtfs:Route](http://vocab.gtfs.org/terms#Route) is a collection of trips which forms a patch a transit vehicle follows.

_Mandatory properties_:
 * [gtfs:shortName](http://vocab.gtfs.org/terms#shortName) - The route_short_name contains the short name of a route. This will often be a short, abstract identifier like "32", "100X", or "Green" that riders use to identify a route, but which doesn't give any indication of what places the route serves. At least one of route_short_name or route_long_name must be specified, or potentially both if appropriate. If the route does not have a short name, please specify a route_long_name and use an empty string as the value for this field.
 * [gtfs:longName](http://vocab.gtfs.org/terms#longName) - The route_long_name contains the full name of a route. This name is generally more descriptive than the route_short_name and will often include the route's destination or stop. At least one of route_short_name or route_long_name must be specified, or potentially both if appropriate. If the route does not have a long name, please specify a route_short_name and use an empty string as the value for this field.
 * [gtfs:routeType](http://vocab.gtfs.org/terms#routeType) - Links to a certain gtfs:RouteType
 * [gtfs:agency](http://vocab.gtfs.org/terms#agency) - Links to an agency (note that this wasn't mandatory in the GTFS CSV spec)

_Optional properties_:
 * [gtfs:description](http://vocab.gtfs.org/terms#description) - The route_desc field contains a description of a route. Please provide useful, quality information. Do not simply duplicate the name of the route. For example, "A trains operate between Inwood-207 St, Manhattan and Far Rockaway-Mott Avenue, Queens at all times. Also from about 6AM until about midnight, additional A trains operate between Inwood-207 St and Lefferts Boulevard (trains typically alternate between Lefferts Blvd and Far Rockaway)."
 * [gtfs:routeUrl](http://vocab.gtfs.org/terms#routeUrl) - The route_url field contains the URL of a web page about that particular route. This should be different from the agency_url.
 * [gtfs:color](http://vocab.gtfs.org/terms#color) - In systems that have colors assigned to routes, the gtfs:color field defines a color that corresponds to a route. The color must be provided as a six-character hexadecimal number, for example, 00FFFF. If no color is specified, the default route:color is white (FFFFFF).
 * [gtfs:textColor](http://vocab.gtfs.org/terms#textColor) - The textColor property can be used to specify a legible color to use for text drawn against a background of route_color. The color must be provided as a six-character hexadecimal number, for example, FFD700. If no color is specified, the default text color is black (000000).
 * [gtfs:sortOrder](http://vocab.gtfs.org/terms#sortOrder) - orders the routes in a way which is ideal for presentation to customers (xsd:nonNegativeInteger)
 * [gtfs:continuousPickupType](http://vocab.gtfs.org/terms#continuousPickupType) - whether a rider can board the vehicle at any point along its travel path. Links to a [gtfs:ContinuousPickup](http://vocab.gtfs.org/terms#ContinuousPickup).
 * [gtfs:continuousDropOffType](http://vocab.gtfs.org/terms#continuousDropOffType) - whether a rider can alight from the vehicle at any point along its travel path. Links to a [gtfs:ContinuousDropOff](http://vocab.gtfs.org/terms#ContinuousDropOff).
 * [gtfs:network](http://vocab.gtfs.org/terms#network) - links to the [gtfs:Network](http://vocab.gtfs.org/terms#Network) the route belongs to
 * [gtfs:cemvSupport](http://vocab.gtfs.org/terms#cemvSupport) - whether riders can use a contactless EMV (Europay, Mastercard and Visa) card or mobile device as fare media on all services of this route. Leave this out when there is no information. This takes precedence over the value of the agency. (xsd:boolean)
 * [gtfs:notice](http://vocab.gtfs.org/terms#notice) - links to a [gtfs:Notice](http://vocab.gtfs.org/terms#Notice) that applies to all trips of the route

### gtfs:RouteType

[gtfs:RouteType](http://vocab.gtfs.org/terms#RouteType) is a class to describe the type of transportation used on a route.

Currently, 10 route types are available:
 1. [gtfs:LightRail](http://vocab.gtfs.org/terms#LightRail) - Tram, Streetcar, Light rail. Any light rail or street level system within a metropolitan area.
 2. [gtfs:Subway](http://vocab.gtfs.org/terms#Subway) - Subway, Metro. Any underground rail system within a metropolitan area.
 3. [gtfs:Rail](http://vocab.gtfs.org/terms#Rail) - Rail. Used for intercity or long-distance travel.
 4. [gtfs:Bus](http://vocab.gtfs.org/terms#Bus) - Bus. Used for short- and long-distance bus routes.
 5. [gtfs:Ferry](http://vocab.gtfs.org/terms#Ferry) - Ferry. Used for short- and long-distance boat service.
 6. [gtfs:CableTram](http://vocab.gtfs.org/terms#CableTram) - Cable tram. Used for street-level rail cars where the cable runs beneath the vehicle.
 7. [gtfs:CableCar](http://vocab.gtfs.org/terms#CableCar) - Aerial lift, suspended cable car (e.g., gondola lift, aerial tramway). Cable transport where cabins, cars, gondolas or open chairs are suspended by means of one or more cables.
 8. [gtfs:Funicular](http://vocab.gtfs.org/terms#Funicular) - Funicular. Any rail system designed for steep inclines.
 9. [gtfs:Trolleybus](http://vocab.gtfs.org/terms#Trolleybus) - Trolleybus. Electric buses that draw power from overhead wires using poles.
 10. [gtfs:Monorail](http://vocab.gtfs.org/terms#Monorail) - Monorail. Railway in which the track consists of a single rail or a beam.

_Changed and deprecated route types_:
 * The meaning of [gtfs:CableCar](http://vocab.gtfs.org/terms#CableCar) has changed. It used to describe street-level cable cars, for which [gtfs:CableTram](http://vocab.gtfs.org/terms#CableTram) must now be used.
 * [gtfs:Gondola](http://vocab.gtfs.org/terms#Gondola) is deprecated. Use [gtfs:CableCar](http://vocab.gtfs.org/terms#CableCar) instead.

### gtfs:Trip

A collection of [gtfs:StopTime](http://vocab.gtfs.org/terms#StopTime)s followed by a transit vehicle.

_Mandatory properties_:
 * [gtfs:route](http://vocab.gtfs.org/terms#route) - the trip follows a certain route
 * [gtfs:service](http://vocab.gtfs.org/terms#service) - follows this [gtfs:Service](http://vocab.gtfs.org/terms#Service) for when the trip operates

_Optional properties_:
 * [gtfs:headsign](http://vocab.gtfs.org/terms#headsign) - The trip_headsign field contains the text that appears on a sign that identifies the trip's destination to passengers. Use this field to distinguish between different patterns of service in the same route. If the headsign changes during a trip, you can override the trip_headsign by specifying values for the the stop_headsign field in stop_times.txt.
 * [gtfs:shortName](http://vocab.gtfs.org/terms#shortName) - The trip_short_name field contains the text that appears in schedules and sign boards to identify the trip to passengers, for example, to identify train numbers for commuter rail trips. If riders do not commonly rely on trip names, please leave this field blank. A trip_short_name value, if provided, should uniquely identify a trip within a service day; it should not be used for destination names or limited/express designations.
 * [gtfs:direction](http://vocab.gtfs.org/terms#direction) - binary value that indicates the direction of travel for a trip. Use this field to distinguish between bi-directional trips with the same route. (xsd:boolean)
 * [gtfs:block](http://vocab.gtfs.org/terms#block) - links to the [gtfs:Block](http://vocab.gtfs.org/terms#Block) to which the trip belongs
 * [gtfs:shape](http://vocab.gtfs.org/terms#shape) - a link to a shape
 * [gtfs:wheelchairAccessible](http://vocab.gtfs.org/terms#wheelchairAccessible) - whether the trip can be accessed by 1 or more wheelchairs.
 * [gtfs:bikesAllowed](http://vocab.gtfs.org/terms#bikesAllowed) - bikes allowed or not (xsd:boolean)
 * [gtfs:carsAllowed](http://vocab.gtfs.org/terms#carsAllowed) - cars allowed or not. Leave this out when there is no information. (xsd:boolean)
 * [gtfs:safeDurationFactor](http://vocab.gtfs.org/terms#safeDurationFactor) - multiplier applied to travel time estimates calculated for on-demand trips (xsd:decimal)
 * [gtfs:safeDurationOffset](http://vocab.gtfs.org/terms#safeDurationOffset) - fixed offset in seconds applied to travel time estimates calculated for on-demand trips (xsd:decimal)
 * [gtfs:notice](http://vocab.gtfs.org/terms#notice) - links to a [gtfs:Notice](http://vocab.gtfs.org/terms#Notice) that applies to the entire trip

### [gtfs:Block](http://vocab.gtfs.org/terms#Block)

A block consists of a single trip or many sequential trips made using the same vehicle, defined by shared service days and block ID. When a block has multiple trips, a passenger can transfer from one trip to the next just by staying in the vehicle.

### [gtfs:StopTime](http://vocab.gtfs.org/terms#StopTime)

_Mandatory properties_ (except for [on-demand transport](#on-demand-transport), where the stop can be replaced):

 * [gtfs:trip](http://vocab.gtfs.org/terms#trip) - link to a trip it is part of
 * [gtfs:stop](http://vocab.gtfs.org/terms#stop) - stop
 * [gtfs:stopSequence](http://vocab.gtfs.org/terms#stopSequence) - The [gtfs:stopSequence](http://vocab.gtfs.org/terms#stopSequence) property identifies the order of the stops for a particular trip. The values must increase along the [gtfs:Trip](http://vocab.gtfs.org/terms#Trip) referenced in the [gtfs:trip](http://vocab.gtfs.org/terms#trip) property.

_Optional properties_:
 * [gtfs:arrivalTime](http://vocab.gtfs.org/terms#arrivalTime) - arrival time given as a __duration__ calculated starting at noon minus 12h, such as `"PT8H30M"^^xsd:duration` for 8:30, or `"PT25H10M"^^xsd:duration` for 1:10 on the next day. Mandatory for the first and the last stop of a trip, and when gtfs:timepoint is 1.
 * [gtfs:departureTime](http://vocab.gtfs.org/terms#departureTime) - departure time given as a __duration__ calculated starting at noon minus 12h, such as `"PT8H31M"^^xsd:duration`. Mandatory in the same cases as gtfs:arrivalTime.
 * [gtfs:headsign](http://vocab.gtfs.org/terms#headsign) - override gtfs:trip's headsign
 * [gtfs:pickupType](http://vocab.gtfs.org/terms#pickupType) - how to get on a transit vehicle at a certain time & location. Links to a [gtfs:SinglePickup](http://vocab.gtfs.org/terms#SinglePickup).
 * [gtfs:dropOffType](http://vocab.gtfs.org/terms#dropOffType) - how to get off a transit vehicle at a certain time & location. Links to a [gtfs:SingleDropOff](http://vocab.gtfs.org/terms#SingleDropOff).
 * [gtfs:continuousPickupType](http://vocab.gtfs.org/terms#continuousPickupType) - whether a rider can board the vehicle at any point along its travel path. Links to a [gtfs:ContinuousPickup](http://vocab.gtfs.org/terms#ContinuousPickup).
 * [gtfs:continuousDropOffType](http://vocab.gtfs.org/terms#continuousDropOffType) - whether a rider can alight from the vehicle at any point along its travel path. Links to a [gtfs:ContinuousDropOff](http://vocab.gtfs.org/terms#ContinuousDropOff).
 * [gtfs:timepoint](http://vocab.gtfs.org/terms#timepoint) - 1: the arrival and departure times are exact. 0: they are approximate and/or interpolated. Times are considered exact when this property is missing. (xsd:integer)
 * [gtfs:distanceTraveled](http://vocab.gtfs.org/terms#distanceTraveled) - Positions a stop as a distance from the first shape point. It represents a real distance traveled along the route in units such as feet or kilometers. This information allows the trip planner to determine how much of the shape to draw when showing part of a trip on the map. The values used for gtfs:distanceTraveled must increase along with gtfs:stopSequence: they cannot be used to show reverse travel along a route. The value is a non-negative number, such as 5.25. (xsd:decimal)

_Properties for on-demand transport_:
 * [gtfs:locationGroup](http://vocab.gtfs.org/terms#locationGroup) - the [gtfs:LocationGroup](http://vocab.gtfs.org/terms#LocationGroup) that is serviced, instead of a gtfs:stop
 * [gtfs:onDemandZone](http://vocab.gtfs.org/terms#onDemandZone) - the [gtfs:OnDemandZone](http://vocab.gtfs.org/terms#OnDemandZone) that is serviced, instead of a gtfs:stop
 * [gtfs:startPickupDropOffWindow](http://vocab.gtfs.org/terms#startPickupDropOffWindow), [gtfs:endPickupDropOffWindow](http://vocab.gtfs.org/terms#endPickupDropOffWindow) - the time that on-demand service becomes available and ends, given as a __duration__ like gtfs:arrivalTime. Use both together, and instead of gtfs:arrivalTime and gtfs:departureTime. They are mandatory with a gtfs:locationGroup or gtfs:onDemandZone. (xsd:duration)
 * [gtfs:pickupBookingRule](http://vocab.gtfs.org/terms#pickupBookingRule), [gtfs:dropOffBookingRule](http://vocab.gtfs.org/terms#dropOffBookingRule) - the [gtfs:BookingRule](http://vocab.gtfs.org/terms#BookingRule) for boarding and for alighting. Recommended when the rider must phone the agency.

### [gtfs:PickupType](http://vocab.gtfs.org/terms#PickupType) and [gtfs:DropOffType](http://vocab.gtfs.org/terms#DropOffType)

Both classes have 2 subclasses: one for pickup or drop off at a stop ([gtfs:SinglePickup](http://vocab.gtfs.org/terms#SinglePickup) and [gtfs:SingleDropOff](http://vocab.gtfs.org/terms#SingleDropOff)), and one for pickup or drop off anywhere along the vehicle's travel path ([gtfs:ContinuousPickup](http://vocab.gtfs.org/terms#ContinuousPickup) and [gtfs:ContinuousDropOff](http://vocab.gtfs.org/terms#ContinuousDropOff)).

4 types are defined which are both a [gtfs:SinglePickup](http://vocab.gtfs.org/terms#SinglePickup) and a [gtfs:SingleDropOff](http://vocab.gtfs.org/terms#SingleDropOff)
 * gtfs:Regular
 * gtfs:NotAvailable
 * gtfs:MustPhone
 * gtfs:MustCoordinateWithDriver

4 types are defined which are both a [gtfs:ContinuousPickup](http://vocab.gtfs.org/terms#ContinuousPickup) and a [gtfs:ContinuousDropOff](http://vocab.gtfs.org/terms#ContinuousDropOff)
 * [gtfs:ContinuousAvailable](http://vocab.gtfs.org/terms#ContinuousAvailable)
 * [gtfs:ContinuousNotAvailable](http://vocab.gtfs.org/terms#ContinuousNotAvailable)
 * [gtfs:MustPhoneForContinuous](http://vocab.gtfs.org/terms#MustPhoneForContinuous)
 * [gtfs:MustCoordinateWithDriverForContinuous](http://vocab.gtfs.org/terms#MustCoordinateWithDriverForContinuous)

### gtfs:Service

A [gtfs:Service](http://vocab.gtfs.org/terms#Service) identifies a set of dates when a service is available for one or more routes. The dates are specified using a weekly schedule with a start and end date, using exceptions for specific dates, or using both.

_Properties for a weekly schedule (use all of them together)_:
 * [gtfs:monday](http://vocab.gtfs.org/terms#monday), [gtfs:tuesday](http://vocab.gtfs.org/terms#tuesday), [gtfs:wednesday](http://vocab.gtfs.org/terms#wednesday), [gtfs:thursday](http://vocab.gtfs.org/terms#thursday), [gtfs:friday](http://vocab.gtfs.org/terms#friday), [gtfs:saturday](http://vocab.gtfs.org/terms#saturday), [gtfs:sunday](http://vocab.gtfs.org/terms#sunday) - whether the service is available on all of these weekdays within the time period (xsd:boolean)
 * [gtfs:startDate](http://vocab.gtfs.org/terms#startDate) - the first date of the weekly schedule (xsd:date)
 * [gtfs:endDate](http://vocab.gtfs.org/terms#endDate) - the last date of the weekly schedule, which is included (xsd:date)

Older data describes this period using dct:temporal with a schema:startDate and a schema:endDate. With the property chains in [alignments-backwards-compatible.ttl](alignments-backwards-compatible.ttl), an OWL 2 RL reasoner derives gtfs:startDate and gtfs:endDate from it. It also derives the weekday properties of a gtfs:Service from its deprecated gtfs:CalendarRule.

_Optional properties (mandatory when there is no weekly schedule)_:
 * [gtfs:serviceRule](http://vocab.gtfs.org/terms#serviceRule) - links to a [gtfs:CalendarDateRule](http://vocab.gtfs.org/terms#CalendarDateRule). Can be used multiple times.

### gtfs:CalendarDateRule

A [gtfs:CalendarDateRule](http://vocab.gtfs.org/terms#CalendarDateRule) defines an exception to a [gtfs:Service](http://vocab.gtfs.org/terms#Service): it adds or removes one date.

_Mandatory properties_:
 * [gtfs:date](http://vocab.gtfs.org/terms#date) - the date the CalendarDateRule applies
 * [gtfs:dateAddition](http://vocab.gtfs.org/terms#dateAddition) - A boolean whether to add (true) or remove (false) a date

### gtfs:FareClass

A fare class defines a class of pricing. A newer and more expressive way to describe fares is given in [Fares v2](#fares-v2). When a feed contains both, consumers should use only one of them, preferably Fares v2.

_Mandatory properties_
 * [gtfs:price](http://vocab.gtfs.org/terms#price) - the price of the fare
 * [gtfs:currency](http://vocab.gtfs.org/terms#currency) - the currency of the price
 * gtfs:paymentMethod - a [gtfs:PaymentMethod](http://vocab.gtfs.org/terms#PaymentMethod): gtfs:OnBoard or gtfs:BeforeBoarding
 * gtfs:transfers - a [gtfs:TransfersAllowedType](http://vocab.gtfs.org/terms#TransfersAllowedType): gtfs:NoTransfersAllowed, gtfs:OneTransfersAllowed, gtfs:TwoTransfersAllowed, gtfs:UnlimitedTransfersAllowed

_Optional properties_
 * gtfs:transferExpiryTime - time until a transfer expires (in seconds)
 * [gtfs:agency](http://vocab.gtfs.org/terms#agency) - the agency this fare belongs to. Mandatory when the feed has multiple agencies.

### gtfs:FareRule

A rule which binds a gtfs:FareClass to a part of the network.

_Mandatory properties_
 * [gtfs:fare](http://vocab.gtfs.org/terms#fare) - links to one gtfs:FareClass

_Optional properties (yet mandatory to use at least 1)_
 * gtfs:route - the fare class is applicable to this route
 * gtfs:originZone - the fare class is applicable to this originZone
 * gtfs:destinationZone - An optional destinationZone can be given as well
 * gtfs:zone - is applicable only within this gtfs:Zone
 * [gtfs:containsZone](http://vocab.gtfs.org/terms#containsZone) - identifies the zones that a rider will enter while using the fare class

### gtfs:Zone

A class to describe a fare zone. It is a subclass of [gtfs:Location](http://vocab.gtfs.org/terms#Location).

_Optional properties_
 * rdfs:label - a label to give to the specific zone

### gtfs:Shape

> Discussion: wouldn't it be better to reuse GML?

A shape exists out of different instances of gtfs:ShapePoint.

_Mandatory properties_:
 * [gtfs:shapePoint](http://vocab.gtfs.org/terms#shapePoint) - links more than  1 [gtfs:ShapePoint](http://vocab.gtfs.org/terms#ShapePoint)s to a Shape.

### gtfs:ShapePoint

_Mandatory properties_:
 * [gtfs:longitude](http://vocab.gtfs.org/terms#longitude), [gtfs:latitude](http://vocab.gtfs.org/terms#latitude) - longitude and latitude in WGS84
 * [gtfs:pointSequence](http://vocab.gtfs.org/terms#pointSequence) - The gtfs:pointSequence field associates the latitude and longitude of a shape point with its sequence order along the shape. The values must increase along the trip.

_Optional properties_:
 * [gtfs:distanceTraveled](http://vocab.gtfs.org/terms#distanceTraveled) - positions a gtfs:ShapePoint as a distance traveled along a shape from the first gtfs:ShapePoint. The value is a non-negative number in the same unit as for each gtfs:StopTime. (xsd:decimal)

### gtfs:Frequency

Describes a frequency of a stop instead of absolute stop times. If a certain gtfs:StopTime is defined, then these stoptimes define the sequence and the time difference between each stop.

_Mandatory properties_
 * gtfs:trip - links to the trip which it applies to
 * gtfs:startTime - specifies the time at which service begins with the specified frequency, given as a __duration__ like gtfs:arrivalTime. (xsd:duration)
 * gtfs:endTime - indicates the time at which service changes to a different frequency (or ceases) at the first stop in the trip, given in the same way. (xsd:duration)
 * gtfs:headwaySeconds - indicates the time between departures from the same stop (headway) for this trip type, during the time interval specified by start_time and end_time.

_Optional properties_
 * [gtfs:usesExactTimes](http://vocab.gtfs.org/terms#usesExactTimes) - false: frequency-based trips are not exactly scheduled. true: frequency-based trips are exactly scheduled. Trips are not exactly scheduled when this property is missing. (xsd:boolean)

### gtfs:TransferRule

Define additional rules for making connections between routes.

_Mandatory properties_:
 * [gtfs:transferType](http://vocab.gtfs.org/terms#transferType) - links to one of the instances of [gtfs:TransferType](http://vocab.gtfs.org/terms#TransferType) below

_Properties that define when the rule applies_:
 * [gtfs:originStop](http://vocab.gtfs.org/terms#originStop), [gtfs:destinationStop](http://vocab.gtfs.org/terms#destinationStop) - the rule applies only when going from this origin to this destination. Optional for a gtfs:InSeatTransfer and a gtfs:NoInSeatTransfer, and mandatory for all other types.
 * [gtfs:originRoute](http://vocab.gtfs.org/terms#originRoute), [gtfs:destinationRoute](http://vocab.gtfs.org/terms#destinationRoute) - the rule applies only when going from this route to this route
 * [gtfs:originTrip](http://vocab.gtfs.org/terms#originTrip), [gtfs:destinationTrip](http://vocab.gtfs.org/terms#destinationTrip) - the rule applies only when going from this trip to this trip. Takes precedence over the routes. Mandatory for a gtfs:InSeatTransfer and a gtfs:NoInSeatTransfer.

_Optional properties (mandatory for a gtfs:MinimumTimeTransfer)_:
 * [gtfs:minimumTransferTime](http://vocab.gtfs.org/terms#minimumTransferTime) - the minimum amount of time in seconds between arrival and departure that is needed to ensure a connection (xsd:nonNegativeInteger)

6 instances of gtfs:TransferType are defined:
 * [gtfs:RecommendedTransfer](http://vocab.gtfs.org/terms#RecommendedTransfer) - a recommended transfer point between routes
 * [gtfs:EnsuredTransfer](http://vocab.gtfs.org/terms#EnsuredTransfer) - the departing vehicle is expected to wait for the arriving one
 * [gtfs:MinimumTimeTransfer](http://vocab.gtfs.org/terms#MinimumTimeTransfer) - the transfer requires the gtfs:minimumTransferTime
 * [gtfs:NoTransfer](http://vocab.gtfs.org/terms#NoTransfer) - transfers are not possible at this location
 * [gtfs:InSeatTransfer](http://vocab.gtfs.org/terms#InSeatTransfer) - passengers can transfer from one trip to another by staying onboard the same vehicle
 * [gtfs:NoInSeatTransfer](http://vocab.gtfs.org/terms#NoInSeatTransfer) - passengers must alight from the vehicle and re-board between sequential trips

### Fares v2

The classes below describe fares in more detail than [gtfs:FareClass](http://vocab.gtfs.org/terms#FareClass) and [gtfs:FareRule](http://vocab.gtfs.org/terms#FareRule). A [gtfs:FareLegRule](http://vocab.gtfs.org/terms#FareLegRule) defines which [gtfs:FareProduct](http://vocab.gtfs.org/terms#FareProduct) is needed for a leg of travel, and a [gtfs:FareTransferRule](http://vocab.gtfs.org/terms#FareTransferRule) defines what happens to the cost when transferring.

#### [gtfs:Network](http://vocab.gtfs.org/terms#Network)

A group of routes. A [gtfs:Route](http://vocab.gtfs.org/terms#Route) is linked to it with [gtfs:network](http://vocab.gtfs.org/terms#network), and can belong to only one network.

_Optional properties_:
 * [gtfs:name](http://vocab.gtfs.org/terms#name) - the name of the network

#### [gtfs:Area](http://vocab.gtfs.org/terms#Area)

A group of stops. A stop, platform or station is linked to it with [gtfs:area](http://vocab.gtfs.org/terms#area). The platforms of a station belong to the same areas as the station, unless they are assigned to other areas.

_Optional properties_:
 * [gtfs:name](http://vocab.gtfs.org/terms#name) - the name of the area as displayed to the rider

#### [gtfs:TimeframeGroup](http://vocab.gtfs.org/terms#TimeframeGroup)

A set of timeframes, such as all peak hours.

_Mandatory properties_:
 * [gtfs:timeframe](http://vocab.gtfs.org/terms#timeframe) - links to a [gtfs:Timeframe](http://vocab.gtfs.org/terms#Timeframe). Can be used multiple times.

#### [gtfs:Timeframe](http://vocab.gtfs.org/terms#Timeframe)

An interval of local time on certain days. Timeframes in the same group that have the same gtfs:Service must not overlap.

_Mandatory properties_:
 * [gtfs:service](http://vocab.gtfs.org/terms#service) - the [gtfs:Service](http://vocab.gtfs.org/terms#Service) with the days on which this applies

_Optional properties_:
 * [gtfs:startTime](http://vocab.gtfs.org/terms#startTime), [gtfs:endTime](http://vocab.gtfs.org/terms#endTime) - the interval, which includes the start time and excludes the end time. Use both together. The local clock time is given as a duration since midnight, such as `"PT7H"` for 07:00 and `"PT24H"` for the end of the day. When left out, the timeframe is the entire day. (xsd:duration)

#### [gtfs:RiderCategory](http://vocab.gtfs.org/terms#RiderCategory)

A category of riders, such as elderly people or students.

_Mandatory properties_:
 * [gtfs:name](http://vocab.gtfs.org/terms#name) - the name as displayed to the rider
 * [gtfs:isDefaultFareCategory](http://vocab.gtfs.org/terms#isDefaultFareCategory) - whether this is the main category to display to riders (xsd:boolean)

_Optional properties_:
 * [gtfs:eligibilityUrl](http://vocab.gtfs.org/terms#eligibilityUrl) - a web page that describes who is eligible for the category

#### [gtfs:FareMedia](http://vocab.gtfs.org/terms#FareMedia)

A physical or virtual holder used for the representation or validation of a fare product.

_Mandatory properties_:
 * [gtfs:fareMediaType](http://vocab.gtfs.org/terms#fareMediaType) - links to a [gtfs:FareMediaType](http://vocab.gtfs.org/terms#FareMediaType): [gtfs:NoFareMedia](http://vocab.gtfs.org/terms#NoFareMedia), [gtfs:PaperTicket](http://vocab.gtfs.org/terms#PaperTicket), [gtfs:TransitCard](http://vocab.gtfs.org/terms#TransitCard), [gtfs:ContactlessEMV](http://vocab.gtfs.org/terms#ContactlessEMV) or [gtfs:MobileApp](http://vocab.gtfs.org/terms#MobileApp)

_Optional properties_:
 * [gtfs:name](http://vocab.gtfs.org/terms#name) - the name of the fare media, recommended for transit cards and mobile apps

#### [gtfs:FareProduct](http://vocab.gtfs.org/terms#FareProduct)

A fare that riders can purchase, or that is taken into account when computing the total fare of a journey with multiple legs. In the CSV specification, multiple rows can have the same fare_product_id. These rows become one gtfs:FareProduct, with a gtfs:FareProductOption for each row.

_Mandatory properties_:
 * [gtfs:fareProductOption](http://vocab.gtfs.org/terms#fareProductOption) - links to a [gtfs:FareProductOption](http://vocab.gtfs.org/terms#FareProductOption). Can be used multiple times.

_Optional properties_:
 * [gtfs:name](http://vocab.gtfs.org/terms#name) - the name as displayed to the rider

#### [gtfs:FareProductOption](http://vocab.gtfs.org/terms#FareProductOption)

The price of a fare product for a certain rider category and fare media.

_Mandatory properties_:
 * [gtfs:price](http://vocab.gtfs.org/terms#price) - the cost, which can be negative for a transfer discount
 * [gtfs:currency](http://vocab.gtfs.org/terms#currency) - the currency of the price

_Optional properties_:
 * [gtfs:riderCategory](http://vocab.gtfs.org/terms#riderCategory) - the [gtfs:RiderCategory](http://vocab.gtfs.org/terms#RiderCategory) that is eligible for this price. When left out, the price is for any category.
 * [gtfs:fareMedia](http://vocab.gtfs.org/terms#fareMedia) - the [gtfs:FareMedia](http://vocab.gtfs.org/terms#FareMedia) that can be used for this price. When left out, the fare media is unknown.

#### [gtfs:FareLegRule](http://vocab.gtfs.org/terms#FareLegRule)

Defines which fare product is required to travel a leg with certain characteristics.

_Mandatory properties_:
 * [gtfs:fareProduct](http://vocab.gtfs.org/terms#fareProduct) - the [gtfs:FareProduct](http://vocab.gtfs.org/terms#FareProduct) that is required

_Properties that define to which legs the rule applies_:
 * [gtfs:network](http://vocab.gtfs.org/terms#network) - the [gtfs:Network](http://vocab.gtfs.org/terms#Network) of the leg
 * [gtfs:originArea](http://vocab.gtfs.org/terms#originArea), [gtfs:destinationArea](http://vocab.gtfs.org/terms#destinationArea) - the [gtfs:Area](http://vocab.gtfs.org/terms#Area) where the leg starts and ends
 * [gtfs:originTimeframeGroup](http://vocab.gtfs.org/terms#originTimeframeGroup), [gtfs:destinationTimeframeGroup](http://vocab.gtfs.org/terms#destinationTimeframeGroup) - the [gtfs:TimeframeGroup](http://vocab.gtfs.org/terms#TimeframeGroup) for the start and the end of the leg

_Optional properties_:
 * [gtfs:fareLegGroup](http://vocab.gtfs.org/terms#fareLegGroup) - the [gtfs:FareLegGroup](http://vocab.gtfs.org/terms#FareLegGroup) the rule belongs to
 * [gtfs:rulePriority](http://vocab.gtfs.org/terms#rulePriority) - the rules with the highest value are selected when multiple rules match (xsd:nonNegativeInteger)

When the rule_priority field exists in the GTFS feed, use gtfs:rulePriority for every rule, with 0 for an empty value. This is needed because it changes the meaning of a network or area that is left out. With a priority, it means that it does not matter for this rule. Without one, it means all networks or areas that are not used by any other rule.

#### [gtfs:FareLegGroup](http://vocab.gtfs.org/terms#FareLegGroup)

A group of fare leg rules, to which fare transfer rules can apply. It has no properties of its own.

#### [gtfs:FareLegJoinRule](http://vocab.gtfs.org/terms#FareLegJoinRule)

Defines when two consecutive legs with a transfer must be considered as a single effective fare leg.

_Mandatory properties_:
 * [gtfs:originNetwork](http://vocab.gtfs.org/terms#originNetwork), [gtfs:destinationNetwork](http://vocab.gtfs.org/terms#destinationNetwork) - the [gtfs:Network](http://vocab.gtfs.org/terms#Network) of the leg before and after the transfer

_Optional properties_:
 * [gtfs:originStop](http://vocab.gtfs.org/terms#originStop), [gtfs:destinationStop](http://vocab.gtfs.org/terms#destinationStop) - the stop or station where the first leg ends and the second leg starts. Use both together. When left out, both legs must use the same station.

#### [gtfs:FareTransferRule](http://vocab.gtfs.org/terms#FareTransferRule)

Defines the cost of a transfer between two legs. It does not apply in the reverse direction.

_Mandatory properties_:
 * [gtfs:fareTransferType](http://vocab.gtfs.org/terms#fareTransferType) - links to a [gtfs:FareTransferType](http://vocab.gtfs.org/terms#FareTransferType), see below

_Optional properties_:
 * [gtfs:originLegGroup](http://vocab.gtfs.org/terms#originLegGroup), [gtfs:destinationLegGroup](http://vocab.gtfs.org/terms#destinationLegGroup) - the [gtfs:FareLegGroup](http://vocab.gtfs.org/terms#FareLegGroup) of the leg before and after the transfer. When left out, the rule applies to all groups that are not used by any other rule.
 * [gtfs:fareProduct](http://vocab.gtfs.org/terms#fareProduct) - the [gtfs:FareProduct](http://vocab.gtfs.org/terms#FareProduct) required to transfer. When left out, the transfer itself costs nothing.
 * [gtfs:transferCount](http://vocab.gtfs.org/terms#transferCount) - the number of consecutive transfers the rule may be applied to, or -1 when there is no limit. Mandatory when both leg groups are the same, and not allowed otherwise. (xsd:integer)
 * [gtfs:durationLimit](http://vocab.gtfs.org/terms#durationLimit) - the duration limit in seconds (xsd:positiveInteger)
 * [gtfs:durationLimitType](http://vocab.gtfs.org/terms#durationLimitType) - links to a [gtfs:DurationLimitType](http://vocab.gtfs.org/terms#DurationLimitType). Mandatory with a gtfs:durationLimit.

3 instances of gtfs:FareTransferType are defined:
 * [gtfs:FirstLegPlusTransfer](http://vocab.gtfs.org/terms#FirstLegPlusTransfer) - the cost is that of the first leg and the transfer
 * [gtfs:BothLegsPlusTransfer](http://vocab.gtfs.org/terms#BothLegsPlusTransfer) - the cost is that of the first leg, the transfer and the second leg
 * [gtfs:TransferOnly](http://vocab.gtfs.org/terms#TransferOnly) - the cost is only that of the transfer

4 instances of gtfs:DurationLimitType are defined. They state between which fare validations of the first and the last leg the limit applies:
 * [gtfs:DepartureToArrival](http://vocab.gtfs.org/terms#DepartureToArrival)
 * [gtfs:DepartureToDeparture](http://vocab.gtfs.org/terms#DepartureToDeparture)
 * [gtfs:ArrivalToDeparture](http://vocab.gtfs.org/terms#ArrivalToDeparture)
 * [gtfs:ArrivalToArrival](http://vocab.gtfs.org/terms#ArrivalToArrival)

### On-demand transport

The classes below describe services that riders must request, also known as GTFS-Flex. They are used by a [gtfs:StopTime](http://vocab.gtfs.org/terms#StopTime).

#### [gtfs:LocationGroup](http://vocab.gtfs.org/terms#LocationGroup)

A group of stops where a rider may request pickup or drop off.

_Mandatory properties_:
 * [gtfs:stop](http://vocab.gtfs.org/terms#stop) - links to a stop in the group. Can be used multiple times.

_Optional properties_:
 * [gtfs:name](http://vocab.gtfs.org/terms#name) - the name as displayed to the rider

#### [gtfs:OnDemandZone](http://vocab.gtfs.org/terms#OnDemandZone)

A zone where riders can request pickup or drop off. This is not a fare zone, for which [gtfs:Zone](http://vocab.gtfs.org/terms#Zone) is used.

_Mandatory properties_:
 * [gtfs:geometry](http://vocab.gtfs.org/terms#geometry) - the Polygon or MultiPolygon, as a GeoJSON literal with the datatype `http://www.opengis.net/ont/geosparql#geoJSONLiteral`

_Optional properties_:
 * [gtfs:name](http://vocab.gtfs.org/terms#name) - the name as displayed to the rider
 * [gtfs:description](http://vocab.gtfs.org/terms#description) - a description that helps to orient riders

#### [gtfs:BookingRule](http://vocab.gtfs.org/terms#BookingRule)

Defines how riders can book an on-demand service.

_Mandatory properties_:
 * [gtfs:bookingType](http://vocab.gtfs.org/terms#bookingType) - links to a [gtfs:BookingType](http://vocab.gtfs.org/terms#BookingType): [gtfs:RealTimeBooking](http://vocab.gtfs.org/terms#RealTimeBooking), [gtfs:SameDayBooking](http://vocab.gtfs.org/terms#SameDayBooking) or [gtfs:PriorDayBooking](http://vocab.gtfs.org/terms#PriorDayBooking)

_Properties for a gtfs:SameDayBooking_:
 * [gtfs:priorNoticeDurationMin](http://vocab.gtfs.org/terms#priorNoticeDurationMin) - minimum number of minutes before travel to make the request. Mandatory. (xsd:integer)
 * [gtfs:priorNoticeDurationMax](http://vocab.gtfs.org/terms#priorNoticeDurationMax) - maximum number of minutes before travel to make the request (xsd:integer)

_Properties for a gtfs:PriorDayBooking_:
 * [gtfs:priorNoticeLastDay](http://vocab.gtfs.org/terms#priorNoticeLastDay), [gtfs:priorNoticeLastTime](http://vocab.gtfs.org/terms#priorNoticeLastTime) - the last day, as a number of days before travel (xsd:integer), and the last time on that day (xsd:duration). Mandatory.
 * [gtfs:priorNoticeService](http://vocab.gtfs.org/terms#priorNoticeService) - the [gtfs:Service](http://vocab.gtfs.org/terms#Service) with the days that are counted, such as business days. When left out, calendar days are counted.

_Optional properties_:
 * [gtfs:priorNoticeStartDay](http://vocab.gtfs.org/terms#priorNoticeStartDay), [gtfs:priorNoticeStartTime](http://vocab.gtfs.org/terms#priorNoticeStartTime) - the earliest day, as a number of days before travel (xsd:integer), and the earliest time on that day (xsd:duration). Use both together. Not for a gtfs:RealTimeBooking, nor together with gtfs:priorNoticeDurationMax.
 * [gtfs:message](http://vocab.gtfs.org/terms#message) - message to riders that book both pickup and drop off
 * [gtfs:pickupMessage](http://vocab.gtfs.org/terms#pickupMessage) - message to riders that have on-demand pickup only
 * [gtfs:dropOffMessage](http://vocab.gtfs.org/terms#dropOffMessage) - message to riders that have on-demand drop off only
 * [gtfs:phone](http://vocab.gtfs.org/terms#phone) - the phone number to call to make the booking request
 * [gtfs:url](http://vocab.gtfs.org/terms#url) - a page with information about the booking rule
 * [gtfs:bookingUrl](http://vocab.gtfs.org/terms#bookingUrl) - an online interface or app where the booking request can be made

### [gtfs:Notice](http://vocab.gtfs.org/terms#Notice)

A text to be displayed to riders, which is already known when the schedule is planned. A [gtfs:Route](http://vocab.gtfs.org/terms#Route), [gtfs:Trip](http://vocab.gtfs.org/terms#Trip) or [gtfs:TripSegment](http://vocab.gtfs.org/terms#TripSegment) is linked to it with [gtfs:notice](http://vocab.gtfs.org/terms#notice). Don't use it for information that has its own property, such as [gtfs:bikesAllowed](http://vocab.gtfs.org/terms#bikesAllowed).

_Mandatory properties_:
 * [gtfs:displayText](http://vocab.gtfs.org/terms#displayText) - the text of the notice. It should be shorter than 250 characters, without formatting such as HTML entities.

### [gtfs:TripSegment](http://vocab.gtfs.org/terms#TripSegment)

A contiguous part of a [gtfs:Trip](http://vocab.gtfs.org/terms#Trip), to which a [gtfs:notice](http://vocab.gtfs.org/terms#notice) can apply.

_Mandatory properties_:
 * [gtfs:trip](http://vocab.gtfs.org/terms#trip) - the [gtfs:Trip](http://vocab.gtfs.org/terms#Trip) the segment is a part of
 * [gtfs:fromStopSequence](http://vocab.gtfs.org/terms#fromStopSequence) - the [gtfs:stopSequence](http://vocab.gtfs.org/terms#stopSequence) of the first stop of the segment (xsd:nonNegativeInteger)
 * [gtfs:toStopSequence](http://vocab.gtfs.org/terms#toStopSequence) - the [gtfs:stopSequence](http://vocab.gtfs.org/terms#stopSequence) of the last stop of the segment, which is included. It cannot be lower than [gtfs:fromStopSequence](http://vocab.gtfs.org/terms#fromStopSequence). (xsd:nonNegativeInteger)

_Optional properties_:
 * [gtfs:notice](http://vocab.gtfs.org/terms#notice) - links to a [gtfs:Notice](http://vocab.gtfs.org/terms#Notice) that applies to this part of the trip

When both numbers are the same, the segment is only the time at that stop, from arrival to departure. Otherwise, it starts at the departure from the first stop and ends at the arrival at the last stop:

```turtle
<#segment> a gtfs:TripSegment ;
           gtfs:trip <#trip> ;
           gtfs:fromStopSequence 3 ;
           gtfs:toStopSequence 5 ;
           gtfs:notice [ a gtfs:Notice ; gtfs:displayText "No catering on this part of the trip" ] .
```

### [gtfs:Attribution](http://vocab.gtfs.org/terms#Attribution)

Identifies an attribution for the dataset, or a subset of it. A [gtfs:Feed](http://vocab.gtfs.org/terms#Feed) is linked to it with [gtfs:attribution](http://vocab.gtfs.org/terms#attribution).

_Mandatory properties_:
 * [gtfs:name](http://vocab.gtfs.org/terms#name) - the name of the organization

_Optional properties_:
 * [gtfs:agency](http://vocab.gtfs.org/terms#agency), [gtfs:route](http://vocab.gtfs.org/terms#route) or [gtfs:trip](http://vocab.gtfs.org/terms#trip) - the only agency, route or trip the attribution applies to. Use at most one of these. When left out, the attribution applies to the whole dataset.
 * [gtfs:url](http://vocab.gtfs.org/terms#url) - the URL of the organization
 * [gtfs:email](http://vocab.gtfs.org/terms#email) - the email address of the organization
 * [gtfs:phone](http://vocab.gtfs.org/terms#phone) - the phone number of the organization
 * [gtfs:isProducer](http://vocab.gtfs.org/terms#isProducer) - whether the organization is a producer (xsd:boolean)
 * [gtfs:isOperator](http://vocab.gtfs.org/terms#isOperator) - whether the organization is an operator (xsd:boolean)
 * [gtfs:isAuthority](http://vocab.gtfs.org/terms#isAuthority) - whether the organization is an authority (xsd:boolean)

At least one of these roles should be true. When one is missing, the organization doesn't have that role.

### Translations and [gtfs:Translation](http://vocab.gtfs.org/terms#Translation)

To translate a text, repeat the property with a language tag for each language:

```turtle
<#stop> gtfs:name "Biel/Bienne" , "Bienne"@fr , "Biel"@de .
```

URLs, email addresses and phone numbers can't have a language tag. To give a different one for each language, link to a [gtfs:Translation](http://vocab.gtfs.org/terms#Translation) with [gtfs:translation](http://vocab.gtfs.org/terms#translation).

_Mandatory properties_:
 * [gtfs:language](http://vocab.gtfs.org/terms#language) - the language of the translation

The translated values use the same properties as the original:

```turtle
<#agency> gtfs:url <https://example.org/> ;
          gtfs:translation [ a gtfs:Translation ; gtfs:language "fr" ; gtfs:url <https://example.org/fr> ] .
```

### Validation

[SHACL shapes](https://opentransport.github.io/linked-gtfs/shacl.ttl) are available to validate data. They check the mandatory properties, the type and format of the values, and the rules for properties that depend on each other. A property that GTFS requires, but that is not mandatory in this specification, gives a warning.

The shapes only check the terms of this specification. Deprecated terms and terms from other vocabularies must be translated first, for example with [alignments-backwards-compatible.ttl](alignments-backwards-compatible.ttl). The type of a linked resource is only checked when the data contains it, so links to resources that are described elsewhere are valid. Rules that need an entire feed are not checked, such as the order of the stops in a trip.

### Deprecated classes

 * [gtfs:CalendarRule](http://vocab.gtfs.org/terms#CalendarRule) - use the weekday properties, [gtfs:startDate](http://vocab.gtfs.org/terms#startDate) and [gtfs:endDate](http://vocab.gtfs.org/terms#endDate) directly on [gtfs:Service](http://vocab.gtfs.org/terms#Service)
 * [gtfs:ServiceRule](http://vocab.gtfs.org/terms#ServiceRule) - use [gtfs:Service](http://vocab.gtfs.org/terms#Service) for a weekly schedule, and [gtfs:CalendarDateRule](http://vocab.gtfs.org/terms#CalendarDateRule) for exceptions on specific dates

### Deprecated properties

These properties duplicate an older property, which must be used instead:
 * [gtfs:timezone](http://vocab.gtfs.org/terms#timezone) - use [gtfs:timeZone](http://vocab.gtfs.org/terms#timeZone)
 * [gtfs:locationCode](http://vocab.gtfs.org/terms#locationCode) - use [gtfs:code](http://vocab.gtfs.org/terms#code)
 * [gtfs:origin](http://vocab.gtfs.org/terms#origin) - use [gtfs:originZone](http://vocab.gtfs.org/terms#originZone)
 * [gtfs:destination](http://vocab.gtfs.org/terms#destination) - use [gtfs:destinationZone](http://vocab.gtfs.org/terms#destinationZone)
 * [gtfs:transferDuration](http://vocab.gtfs.org/terms#transferDuration) - use [gtfs:transferExpiryTime](http://vocab.gtfs.org/terms#transferExpiryTime)

### Changed datatypes

The range of [gtfs:startTime](http://vocab.gtfs.org/terms#startTime) and [gtfs:endTime](http://vocab.gtfs.org/terms#endTime) used to be xsd:string, with values such as `"06:00:00"`. It is now xsd:duration, like all other times: `"PT6H"^^xsd:duration`. The SHACL shapes give a warning for the old notation.

The range of [gtfs:contactUrl](http://vocab.gtfs.org/terms#contactUrl) used to be xsd:string. It is now xsd:anyURI: `"https://example.org/contact"^^xsd:anyURI`. The SHACL shapes give a warning for other notations.

### Alignments with other vocabularies

This specification used to reuse properties from other vocabularies. Each of them now has a GTFS specific property instead. [alignments-backwards-compatible.ttl](alignments-backwards-compatible.ttl) declares them as equivalent, so an OWL 2 RL reasoner can translate in both directions.

| GTFS property | Equivalent property |
|:----|:----|
| [gtfs:name](http://vocab.gtfs.org/terms#name) | foaf:name |
| [gtfs:url](http://vocab.gtfs.org/terms#url) | foaf:page |
| [gtfs:phone](http://vocab.gtfs.org/terms#phone) | foaf:phone |
| [gtfs:latitude](http://vocab.gtfs.org/terms#latitude) | geo:lat |
| [gtfs:longitude](http://vocab.gtfs.org/terms#longitude) | geo:long |
| [gtfs:identifier](http://vocab.gtfs.org/terms#identifier) | dct:identifier |
| [gtfs:description](http://vocab.gtfs.org/terms#description) | dct:description |
| [gtfs:language](http://vocab.gtfs.org/terms#language) | dct:language |
| [gtfs:date](http://vocab.gtfs.org/terms#date) | dct:date |
| [gtfs:price](http://vocab.gtfs.org/terms#price) | schema:price |
| [gtfs:currency](http://vocab.gtfs.org/terms#currency) | schema:priceCurrency |
| [gtfs:title](http://vocab.gtfs.org/terms#title) | dct:title |
| [gtfs:issued](http://vocab.gtfs.org/terms#issued) | dct:issued |
| [gtfs:modified](http://vocab.gtfs.org/terms#modified) | dct:modified |
| [gtfs:contactPoint](http://vocab.gtfs.org/terms#contactPoint) | dcat:contactPoint |
| [gtfs:spatial](http://vocab.gtfs.org/terms#spatial) | dct:spatial |
| [gtfs:publisher](http://vocab.gtfs.org/terms#publisher) | dct:publisher |
| [gtfs:accrualPeriodicity](http://vocab.gtfs.org/terms#accrualPeriodicity) | dct:accrualPeriodicity |
| [gtfs:distribution](http://vocab.gtfs.org/terms#distribution) | dcat:distribution |
| [gtfs:version](http://vocab.gtfs.org/terms#version) | schema:version |
| [gtfs:license](http://vocab.gtfs.org/terms#license) | dct:license |

The same file also states that:
 * a [gtfs:Feed](http://vocab.gtfs.org/terms#Feed) is a [dcat:Dataset](http://www.w3.org/ns/dcat#Dataset) with the theme [Transport](http://eurovoc.europa.eu/2015) from the EuroVoc taxonomy
 * an [gtfs:Agency](http://vocab.gtfs.org/terms#Agency) is a [foaf:Agent](http://xmlns.com/foaf/0.1/Agent)
 * a [gtfs:FareClass](http://vocab.gtfs.org/terms#FareClass) is a [schema:PriceSpecification](http://schema.org/PriceSpecification)
