# GridTile


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**x** | **int** |  | [optional] 
**y** | **int** |  | [optional] 
**w** | **int** |  | [optional] 
**h** | **int** |  | [optional] 

## Example

```python
from caraer_client.models.grid_tile import GridTile

# TODO update the JSON string below
json = "{}"
# create an instance of GridTile from a JSON string
grid_tile_instance = GridTile.from_json(json)
# print the JSON string representation of the object
print(GridTile.to_json())

# convert the object into a dict
grid_tile_dict = grid_tile_instance.to_dict()
# create an instance of GridTile from a dict
grid_tile_from_dict = GridTile.from_dict(grid_tile_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


