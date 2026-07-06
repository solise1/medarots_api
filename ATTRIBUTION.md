# Attribution & Licensing

## Disclaimer

The Medarot franchise and all associated characters, names, and indicia are trademarks of Imagineer Co., Ltd. This API is an unofficial, fan-created resource and is not endorsed by, affiliated with, or sponsored by Imagineer Co., Ltd.

## Third-Party Data Sources & Licenses

The data served by this API is compiled from the following sources. Their respective licenses apply to the portions of the dataset derived from them.

### Medapedia

Source: [Medapedia](https://medarot.meowcorp.us/wiki/Medapedia)

License: [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/)

Most information served across the API, including Actions, Attributes, Designers, Leg Types, Medals, Medapart names, Medarots, and Skills. This applies to both the main and the m2core endpoints. The only data that doesn't come from Medapedia is noted below in the respective sections.

The following changes have been applied to the original Medapedia data:

- Renamed "Burn" -> "Flow".

- Renamed specific Medarots in `api/v1/m2core/medarots` to match their in-game names. Their names are unchanged in `api/v1/medarots`.

- Reworded some descriptions.

Attribution: The source page URLs are included in every API endpoint response.

### Medabots Wiki (Fandom)

Source: [Medabots Wiki](https://medabots.fandom.com/wiki/Medabots_Wiki)

License: [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/)

Data Used: Japanese names for Attributes (served in the japanese field in api/v1/attributes).

Attribution: The specific page consulted and its authors can be found at: [Attribute page](https://medabots.fandom.com/wiki/Attribute). This URL is also included in the relevant API endpoint.

### Game derived data

The following data was typed out by me and is not derived from the fan wikis:

- In-game Medapart data (m2core/medaparts)

- In-game Leg Type data (m2core/leg_types)

Licensed under CC BY-NC-SA 3.0 to the extent of my contributions. To provide credit for these specific portions, please link to this repository. Do not attribute the entire API dataset to me.
