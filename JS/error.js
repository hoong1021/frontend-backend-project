export function formatErrorDetail(detail) {
  if (Array.isArray(detail)) {
    const fieldErrors = {}
    const messages = []

    for (const item of detail) {
      if (!item || typeof item !== 'object') continue

      const { type, loc, msg } = item
      if (type === 'json_invalid') {
        messages.push('JSON decode Error')
        continue
      }

      const field = Array.isArray(loc) && loc.length > 0 ? loc.slice(1).filter(ele => typeof ele === 'string').join('.') : null
      const text = typeof msg === 'string' && msg.trim() ? msg : 'Validation Error'

      if (typeof field === 'string') {
        fieldErrors[field] ??= text
      }

      messages.push(typeof field === 'string' ? `${field}: ${text}` : text)
    }

    return {
      kind: 'validation',
      banner: messages[0] ?? 'Validation Error',
      messages,
      fieldErrors
    }
  }

  if (typeof detail === 'string') {
    const trimDetail = detail.trim()
    const safeText = trimDetail.length > 0 ? trimDetail : 'Request Fail'
    return {
      kind: 'text',
      banner: safeText,
      messages: [safeText],
      fieldErrors: {}
    }
  }


  if (typeof detail === 'object') {

   }
}