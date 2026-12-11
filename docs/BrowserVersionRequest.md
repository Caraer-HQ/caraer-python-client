# BrowserVersionRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**version** | **str** |  | [optional] 

## Example

```python
from caraer_client.models.browser_version_request import BrowserVersionRequest

# TODO update the JSON string below
json = "{}"
# create an instance of BrowserVersionRequest from a JSON string
browser_version_request_instance = BrowserVersionRequest.from_json(json)
# print the JSON string representation of the object
print(BrowserVersionRequest.to_json())

# convert the object into a dict
browser_version_request_dict = browser_version_request_instance.to_dict()
# create an instance of BrowserVersionRequest from a dict
browser_version_request_from_dict = BrowserVersionRequest.from_dict(browser_version_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


