# Refresh


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**refresh_token** | **str** |  | [optional] 
**session_id** | **str** |  | [optional] 

## Example

```python
from caraer_client.models.refresh import Refresh

# TODO update the JSON string below
json = "{}"
# create an instance of Refresh from a JSON string
refresh_instance = Refresh.from_json(json)
# print the JSON string representation of the object
print(Refresh.to_json())

# convert the object into a dict
refresh_dict = refresh_instance.to_dict()
# create an instance of Refresh from a dict
refresh_from_dict = Refresh.from_dict(refresh_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


