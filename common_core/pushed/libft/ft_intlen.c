int	ft_intlen(int n)
{
	int	count;

	count = 0;
	if (!n)
		return (1);
	if (n < 0)
		count++;
	while (n != 0)
	{
		count++;
		n /= 10;
	}
	return (count);
}
