# Edit


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**key** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**folder** | **str** |  | [optional] 
**category** | **str** |  | [optional] 
**visibility** | **str** |  | [optional] 

## Example

```python
from caraer_client.models.edit import Edit

# TODO update the JSON string below
json = "{}"
# create an instance of Edit from a JSON string
edit_instance = Edit.from_json(json)
# print the JSON string representation of the object
print(Edit.to_json())

# convert the object into a dict
edit_dict = edit_instance.to_dict()
# create an instance of Edit from a dict
edit_from_dict = Edit.from_dict(edit_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


