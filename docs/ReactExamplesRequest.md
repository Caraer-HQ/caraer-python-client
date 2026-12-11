# ReactExamplesRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object** | **str** |  | [optional] 
**record_uuid** | **str** |  | [optional] 
**previews** | **List[str]** |  | [optional] 

## Example

```python
from caraer_client.models.react_examples_request import ReactExamplesRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ReactExamplesRequest from a JSON string
react_examples_request_instance = ReactExamplesRequest.from_json(json)
# print the JSON string representation of the object
print(ReactExamplesRequest.to_json())

# convert the object into a dict
react_examples_request_dict = react_examples_request_instance.to_dict()
# create an instance of ReactExamplesRequest from a dict
react_examples_request_from_dict = ReactExamplesRequest.from_dict(react_examples_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


