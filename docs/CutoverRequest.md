# CutoverRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**expected_deployment_id** | **str** |  | [optional] 

## Example

```python
from caraer_client.models.cutover_request import CutoverRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CutoverRequest from a JSON string
cutover_request_instance = CutoverRequest.from_json(json)
# print the JSON string representation of the object
print(CutoverRequest.to_json())

# convert the object into a dict
cutover_request_dict = cutover_request_instance.to_dict()
# create an instance of CutoverRequest from a dict
cutover_request_from_dict = CutoverRequest.from_dict(cutover_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


