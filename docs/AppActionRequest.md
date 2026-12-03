# AppActionRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**operation** | **str** |  | [optional] 
**request_id** | **str** |  | [optional] 
**record_uuid** | **str** | UUID of the record in context | [optional] 
**object** | **str** | Object name in context | [optional] 
**view_id** | **str** | View ID in context | [optional] 
**trait** | **str** | Trait name in context | [optional] 
**view_data** | **Dict[str, Optional[object]]** | Current view data for rebuilding the active index | [optional] 
**settings_values** | **Dict[str, Optional[object]]** | Values for settingsSchema fields supplied at trigger time | [optional] 

## Example

```python
from caraer_client.models.app_action_request import AppActionRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AppActionRequest from a JSON string
app_action_request_instance = AppActionRequest.from_json(json)
# print the JSON string representation of the object
print(AppActionRequest.to_json())

# convert the object into a dict
app_action_request_dict = app_action_request_instance.to_dict()
# create an instance of AppActionRequest from a dict
app_action_request_from_dict = AppActionRequest.from_dict(app_action_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


