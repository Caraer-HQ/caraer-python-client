# Item


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**index** | **int** |  | [optional] 
**outcome** | **str** |  | [optional] 
**uuid** | **str** |  | [optional] 
**client_ref** | **str** |  | [optional] 
**created** | **bool** |  | [optional] 
**code** | **str** |  | [optional] 
**message** | **str** |  | [optional] 
**errors** | **List[Dict[str, Optional[object]]]** |  | [optional] 
**record_write_outcome** | **str** |  | [optional] 
**diagnostic_id** | **str** |  | [optional] 

## Example

```python
from caraer_client.models.item import Item

# TODO update the JSON string below
json = "{}"
# create an instance of Item from a JSON string
item_instance = Item.from_json(json)
# print the JSON string representation of the object
print(Item.to_json())

# convert the object into a dict
item_dict = item_instance.to_dict()
# create an instance of Item from a dict
item_from_dict = Item.from_dict(item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


