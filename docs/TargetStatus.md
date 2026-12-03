# TargetStatus


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**deployment** | [**WebsiteDeployment**](WebsiteDeployment.md) |  | [optional] 
**checked_at** | **int** |  | [optional] 
**unavailable** | **bool** |  | [optional] 

## Example

```python
from caraer_client.models.target_status import TargetStatus

# TODO update the JSON string below
json = "{}"
# create an instance of TargetStatus from a JSON string
target_status_instance = TargetStatus.from_json(json)
# print the JSON string representation of the object
print(TargetStatus.to_json())

# convert the object into a dict
target_status_dict = target_status_instance.to_dict()
# create an instance of TargetStatus from a dict
target_status_from_dict = TargetStatus.from_dict(target_status_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


