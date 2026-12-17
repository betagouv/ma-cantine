const createCopy = (array) => {
  return JSON.parse(JSON.stringify(array))
}

const removeDuplicate = (lists) => [...new Set(lists.flat())]

export default { createCopy, removeDuplicate }
