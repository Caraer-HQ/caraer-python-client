# Tile


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**x** | **int** |  | [optional] 
**y** | **int** |  | [optional] 
**w** | **int** |  | [optional] 
**h** | **int** |  | [optional] 
**preview** | **str** |  | [optional] 
**widget** | [**AnalyticsWidgetConfig**](AnalyticsWidgetConfig.md) |  | [optional] 
**record_module** | [**CmsPreviewConfiguration**](CmsPreviewConfiguration.md) |  | [optional] 
**relation_selection** | **Dict[str, List[str]]** |  | [optional] 

## Example

```python
from caraer_client.models.tile import Tile

# TODO update the JSON string below
json = "{}"
# create an instance of Tile from a JSON string
tile_instance = Tile.from_json(json)
# print the JSON string representation of the object
print(Tile.to_json())

# convert the object into a dict
tile_dict = tile_instance.to_dict()
# create an instance of Tile from a dict
tile_from_dict = Tile.from_dict(tile_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


