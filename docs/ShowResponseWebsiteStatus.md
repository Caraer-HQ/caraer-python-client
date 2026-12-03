# ShowResponseWebsiteStatus

Represents the response for viewing or showing a specific resource.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** | A message detailing the result of the operation. | [optional] 
**data** | [**WebsiteStatus**](WebsiteStatus.md) | The data payload of the response, if any. | [optional] 

## Example

```python
from caraer_client.models.show_response_website_status import ShowResponseWebsiteStatus

# TODO update the JSON string below
json = "{}"
# create an instance of ShowResponseWebsiteStatus from a JSON string
show_response_website_status_instance = ShowResponseWebsiteStatus.from_json(json)
# print the JSON string representation of the object
print(ShowResponseWebsiteStatus.to_json())

# convert the object into a dict
show_response_website_status_dict = show_response_website_status_instance.to_dict()
# create an instance of ShowResponseWebsiteStatus from a dict
show_response_website_status_from_dict = ShowResponseWebsiteStatus.from_dict(show_response_website_status_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


