# WebsiteDeployment


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**status** | **str** |  | [optional] 

## Example

```python
from caraer_client.models.website_deployment import WebsiteDeployment

# TODO update the JSON string below
json = "{}"
# create an instance of WebsiteDeployment from a JSON string
website_deployment_instance = WebsiteDeployment.from_json(json)
# print the JSON string representation of the object
print(WebsiteDeployment.to_json())

# convert the object into a dict
website_deployment_dict = website_deployment_instance.to_dict()
# create an instance of WebsiteDeployment from a dict
website_deployment_from_dict = WebsiteDeployment.from_dict(website_deployment_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


