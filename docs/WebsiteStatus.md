# WebsiteStatus


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**production** | [**TargetStatus**](TargetStatus.md) |  | [optional] 
**preview** | [**TargetStatus**](TargetStatus.md) |  | [optional] 
**module_builds** | [**List[Status]**](Status.md) |  | [optional] 

## Example

```python
from caraer_client.models.website_status import WebsiteStatus

# TODO update the JSON string below
json = "{}"
# create an instance of WebsiteStatus from a JSON string
website_status_instance = WebsiteStatus.from_json(json)
# print the JSON string representation of the object
print(WebsiteStatus.to_json())

# convert the object into a dict
website_status_dict = website_status_instance.to_dict()
# create an instance of WebsiteStatus from a dict
website_status_from_dict = WebsiteStatus.from_dict(website_status_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


