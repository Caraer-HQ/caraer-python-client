# Props


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**fields** | **Dict[str, Optional[object]]** |  | [optional] 
**raw_fields** | **Dict[str, Optional[object]]** |  | [optional] 
**record** | **Dict[str, str]** |  | [optional] 
**module** | **Dict[str, str]** |  | [optional] 

## Example

```python
from caraer_client.models.props import Props

# TODO update the JSON string below
json = "{}"
# create an instance of Props from a JSON string
props_instance = Props.from_json(json)
# print the JSON string representation of the object
print(Props.to_json())

# convert the object into a dict
props_dict = props_instance.to_dict()
# create an instance of Props from a dict
props_from_dict = Props.from_dict(props_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


