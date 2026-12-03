# ShowResponseDownload

Represents the response for viewing or showing a specific resource.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** | A message detailing the result of the operation. | [optional] 
**data** | [**Download**](Download.md) | The data payload of the response, if any. | [optional] 

## Example

```python
from caraer_client.models.show_response_download import ShowResponseDownload

# TODO update the JSON string below
json = "{}"
# create an instance of ShowResponseDownload from a JSON string
show_response_download_instance = ShowResponseDownload.from_json(json)
# print the JSON string representation of the object
print(ShowResponseDownload.to_json())

# convert the object into a dict
show_response_download_dict = show_response_download_instance.to_dict()
# create an instance of ShowResponseDownload from a dict
show_response_download_from_dict = ShowResponseDownload.from_dict(show_response_download_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


