# ShowResponseVersion

Represents the response for viewing or showing a specific resource.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** | A message detailing the result of the operation. | [optional] 
**data** | [**Version**](Version.md) | The data payload of the response, if any. | [optional] 

## Example

```python
from caraer_client.models.show_response_version import ShowResponseVersion

# TODO update the JSON string below
json = "{}"
# create an instance of ShowResponseVersion from a JSON string
show_response_version_instance = ShowResponseVersion.from_json(json)
# print the JSON string representation of the object
print(ShowResponseVersion.to_json())

# convert the object into a dict
show_response_version_dict = show_response_version_instance.to_dict()
# create an instance of ShowResponseVersion from a dict
show_response_version_from_dict = ShowResponseVersion.from_dict(show_response_version_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


